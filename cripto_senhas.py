"""Cofre local de senhas: AES-256-GCM autenticado com derivação Argon2id."""
import base64
import json
import os
import secrets
from pathlib import Path

from argon2.low_level import Type, hash_secret_raw
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

TOKEN_PREFIX = 'enc:v1:'
AAD_PASSWORD = b'CentralInstalacao:senha:v1'
AAD_VERIFIER = b'CentralInstalacao:cofre:v1'
VERIFIER_PLAIN = b'CentralInstalacao cofre AES-256-GCM Argon2id v1'
NONCE_LEN = 12
DEFAULT_PARAMS = {
    'time_cost': 3,
    'memory_cost': 65536,
    'parallelism': 4,
    'hash_len': 32,
    'salt_len': 16,
}
MIN_MASTER_LENGTH = 8


class VaultError(Exception):
    """Falha genérica do cofre."""


class VaultLocked(VaultError):
    """O cofre precisa ser desbloqueado ou criado."""


class VaultCancelled(VaultError):
    """O usuário cancelou o diálogo do cofre."""


class InvalidMasterPassword(VaultError):
    """Senha mestra incorreta."""


def _b64(data):
    return base64.b64encode(data).decode('ascii')


def _unb64(text):
    try:
        return base64.b64decode(text.encode('ascii'), validate=True)
    except (ValueError, UnicodeError) as exc:
        raise VaultError('Conteúdo do cofre inválido.') from exc


def vault_exists(path):
    return Path(path).is_file()


def is_encrypted(value):
    return isinstance(value, str) and value.startswith(TOKEN_PREFIX)


def derive_key(password, salt, params):
    if not isinstance(password, str) or len(password) < MIN_MASTER_LENGTH:
        raise VaultError('A senha mestra precisa ter pelo menos %d caracteres.' % MIN_MASTER_LENGTH)
    try:
        return hash_secret_raw(
            secret=password.encode('utf-8'),
            salt=salt,
            time_cost=int(params['time_cost']),
            memory_cost=int(params['memory_cost']),
            parallelism=int(params['parallelism']),
            hash_len=int(params['hash_len']),
            type=Type.ID,
            version=19,
        )
    except (KeyError, TypeError, ValueError) as exc:
        raise VaultError('Parâmetros Argon2id inválidos.') from exc


def _validated_params(params):
    p = {key: int(params[key]) for key in ('time_cost', 'memory_cost', 'parallelism', 'hash_len', 'salt_len')}
    if not (1 <= p['time_cost'] <= 20 and 8 * p['parallelism'] <= p['memory_cost'] <= 4 * 1024 * 1024):
        raise VaultError('Parâmetros Argon2id fora dos limites.')
    if not (1 <= p['parallelism'] <= 32 and 16 <= p['hash_len'] <= 64 and 8 <= p['salt_len'] <= 64):
        raise VaultError('Parâmetros Argon2id inválidos.')
    return p


def create_vault(path, password, params=None):
    """Cria o arquivo do cofre e retorna a chave derivada (32 bytes) em memória."""
    if not isinstance(password, str) or len(password) < MIN_MASTER_LENGTH:
        raise VaultError('A senha mestra precisa ter pelo menos %d caracteres.' % MIN_MASTER_LENGTH)
    raw_params = dict(DEFAULT_PARAMS)
    if params:
        raw_params.update(params)
    p = _validated_params(raw_params)
    salt = os.urandom(p['salt_len'])
    key = derive_key(password, salt, p)
    nonce = os.urandom(NONCE_LEN)
    verifier = _b64(nonce) + '.' + _b64(AESGCM(key).encrypt(nonce, VERIFIER_PLAIN, AAD_VERIFIER))
    document = {
        'version': 1,
        'cipher': 'AES-256-GCM',
        'kdf': 'Argon2id',
        'params': p,
        'salt': _b64(salt),
        'verifier': verifier,
    }
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix('.tmp')
    tmp.write_text(json.dumps(document, ensure_ascii=False, indent=2), encoding='utf-8')
    tmp.replace(target)
    return key


def load_vault_metadata(path):
    target = Path(path)
    if not target.is_file():
        raise VaultError('Cofre de senhas não encontrado.')
    try:
        document = json.loads(target.read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        raise VaultError('Arquivo do cofre inválido ou corrompido.') from exc
    if not isinstance(document, dict) or document.get('version') != 1 or document.get('cipher') != 'AES-256-GCM' or document.get('kdf') != 'Argon2id':
        raise VaultError('Formato do cofre não reconhecido.')
    if not isinstance(document.get('params'), dict) or not isinstance(document.get('salt'), str) or not isinstance(document.get('verifier'), str):
        raise VaultError('Metadados do cofre incompletos.')
    return document


def unlock_vault(path, password):
    document = load_vault_metadata(path)
    try:
        params = _validated_params(document['params'])
        salt = _unb64(document['salt'])
        if len(salt) != params['salt_len']:
            raise VaultError('Sal do cofre inválido.')
        key = derive_key(password, salt, params)
        nonce_text, cipher_text = document['verifier'].split('.', 1)
        nonce = _unb64(nonce_text)
        cipher = _unb64(cipher_text)
        if len(nonce) != NONCE_LEN:
            raise VaultError('Nonce do cofre inválido.')
        plain = AESGCM(key).decrypt(nonce, cipher, AAD_VERIFIER)
        if not secrets.compare_digest(plain, VERIFIER_PLAIN):
            raise VaultError('Verificador do cofre inválido.')
        return key
    except InvalidTag as exc:
        raise InvalidMasterPassword('Senha mestra incorreta.') from exc
    except (KeyError, ValueError, UnicodeError) as exc:
        raise VaultError('Cofre de senhas corrompido.') from exc


def encrypt_password(key, password):
    if not key:
        raise VaultLocked('O cofre de senhas está bloqueado.')
    text = str(password)
    if not text:
        return ''
    nonce = os.urandom(NONCE_LEN)
    cipher = AESGCM(key).encrypt(nonce, text.encode('utf-8'), AAD_PASSWORD)
    return TOKEN_PREFIX + _b64(nonce + cipher)


def decrypt_password(key, token):
    if not key:
        raise VaultLocked('O cofre de senhas está bloqueado.')
    if not is_encrypted(token):
        raise VaultError('Token de senha inválido.')
    raw = _unb64(token[len(TOKEN_PREFIX):])
    if len(raw) <= NONCE_LEN + 16:
        raise VaultError('Token de senha inválido.')
    nonce, cipher = raw[:NONCE_LEN], raw[NONCE_LEN:]
    try:
        return AESGCM(key).decrypt(nonce, cipher, AAD_PASSWORD).decode('utf-8')
    except (InvalidTag, UnicodeDecodeError) as exc:
        raise VaultError('Não foi possível descriptografar a senha. O cofre pode ser de outro usuário/perfil ou estar corrompido.') from exc


def normalize_items(items):
    """Separa tokens criptografados no carregamento. Retorna (bloqueadas, texto_simples)."""
    has_locked = False
    has_plain = False
    for item in items:
        if not isinstance(item, dict):
            continue
        password = item.get('password', '')
        if is_encrypted(password):
            item['password_enc'] = password
            item['password'] = ''
            has_locked = True
        elif isinstance(password, str) and password:
            has_plain = True
    return has_locked, has_plain


def decrypt_items(items, key):
    """Descriptografa tokens para uso em memória; retorna a própria lista."""
    for item in items:
        if not isinstance(item, dict):
            continue
        token = item.get('password_enc', '')
        if token:
            item['password'] = decrypt_password(key, token)
            item.pop('password_enc', None)
    return items


def tokenize_items(items, key):
    """Devolve cópias seguras para gravar em disco; nunca grava senha em texto simples."""
    result = []
    for item in items:
        copy = {k: v for k, v in item.items() if k != 'password_enc'}
        password = item.get('password', '')
        pending = item.get('password_enc', '')
        if isinstance(password, str) and password:
            cipher = password if is_encrypted(password) else encrypt_password(key, password)
        elif pending:
            cipher = pending if is_encrypted(pending) else encrypt_password(key, pending)
        else:
            cipher = ''
        copy['password'] = cipher
        result.append(copy)
    return result


def encrypt_backup_file(path, key):
    """Criptografa senhas em texto simples de um backup existente. Retorna True se alterou."""
    if not key:
        return False
    target = Path(path)
    try:
        data = json.loads(target.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return False
    if not isinstance(data, list):
        return False
    changed = False
    for item in data:
        if not isinstance(item, dict):
            continue
        password = item.get('password', '')
        if isinstance(password, str) and password and not is_encrypted(password):
            item['password'] = encrypt_password(key, password)
            item.pop('password_enc', None)
            changed = True
    if changed:
        tmp = target.with_suffix('.tmp')
        tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
        tmp.replace(target)
    return changed
