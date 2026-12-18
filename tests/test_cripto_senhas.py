import json
import tempfile
import unittest
from pathlib import Path

import cripto_senhas as cofre


LOW_PARAMS = {
    "time_cost": 1,
    "memory_cost": 1024,
    "parallelism": 1,
    "hash_len": 32,
    "salt_len": 16,
}


class PasswordVaultTest(unittest.TestCase):
    def test_default_parameters_are_strong(self):
        self.assertEqual(cofre.DEFAULT_PARAMS["time_cost"], 3)
        self.assertEqual(cofre.DEFAULT_PARAMS["memory_cost"], 65536)
        self.assertEqual(cofre.DEFAULT_PARAMS["parallelism"], 4)
        self.assertEqual(cofre.DEFAULT_PARAMS["hash_len"], 32)
        self.assertEqual(cofre.MIN_MASTER_LENGTH, 8)
        self.assertEqual(cofre.TOKEN_PREFIX, "enc:v1:")

    def test_create_and_unlock_vault_never_store_plaintext(self):
        with tempfile.TemporaryDirectory() as folder:
            vault = Path(folder) / "cofre_senhas.json"
            password = "Uma Frase Mestra Longa 1.3.1!"
            key = cofre.create_vault(vault, password, LOW_PARAMS)
            raw = vault.read_text(encoding="utf-8")
            metadata = json.loads(raw)
            self.assertEqual(metadata["cipher"], "AES-256-GCM")
            self.assertEqual(metadata["kdf"], "Argon2id")
            self.assertEqual(metadata["params"]["memory_cost"], 1024)
            self.assertNotIn(password, raw)
            self.assertEqual(len(key), 32)
            self.assertEqual(cofre.unlock_vault(vault, password), key)

    def test_wrong_master_password_and_tampering_are_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            vault = Path(folder) / "cofre_senhas.json"
            cofre.create_vault(vault, "Senha Mestra Correta", LOW_PARAMS)
            with self.assertRaises(cofre.InvalidMasterPassword):
                cofre.unlock_vault(vault, "Senha Mestra Errada")
            metadata = json.loads(vault.read_text(encoding="utf-8"))
            metadata["verifier"] = metadata["verifier"][:-4] + "AAAA"
            vault.write_text(json.dumps(metadata), encoding="utf-8")
            with self.assertRaises(cofre.VaultError):
                cofre.unlock_vault(vault, "Senha Mestra Correta")
            vault.write_text("{corrompido", encoding="utf-8")
            with self.assertRaises(cofre.VaultError):
                cofre.unlock_vault(vault, "Senha Mestra Correta")
            with self.assertRaises(cofre.VaultError):
                cofre.create_vault(Path(folder) / "curta.json", "1234567", LOW_PARAMS)

    def test_encrypt_decrypt_is_authenticated_and_uses_random_nonces(self):
        with tempfile.TemporaryDirectory() as folder:
            vault = Path(folder) / "cofre.json"
            key = cofre.create_vault(vault, "Mestra Segura 1.3.1", LOW_PARAMS)
            first = cofre.encrypt_password(key, "segredo-do-zip")
            second = cofre.encrypt_password(key, "segredo-do-zip")
            self.assertTrue(first.startswith(cofre.TOKEN_PREFIX))
            self.assertNotEqual(first, second)
            self.assertNotIn("segredo-do-zip", first)
            self.assertEqual(cofre.decrypt_password(key, first), "segredo-do-zip")
            self.assertEqual(cofre.decrypt_password(key, second), "segredo-do-zip")
            tampered = first[:-2] + ("AA" if first[-2:] != "AA" else "BB")
            with self.assertRaises(cofre.VaultError):
                cofre.decrypt_password(key, tampered)
            with self.assertRaises(cofre.VaultError):
                cofre.decrypt_password(key, "texto-sem-token")
            with self.assertRaises(cofre.VaultLocked):
                cofre.encrypt_password(None, "x")
            other = cofre.create_vault(Path(folder) / "outro.json", "Outra Mestra 1.3.1", LOW_PARAMS)
            with self.assertRaises(cofre.VaultError):
                cofre.decrypt_password(other, first)
            self.assertEqual(cofre.encrypt_password(key, ""), "")

    def test_items_roundtrip_and_tokens_preserved_while_locked(self):
        with tempfile.TemporaryDirectory() as folder:
            key = cofre.create_vault(Path(folder) / "cofre.json", "Mestra Segura 1.3.1", LOW_PARAMS)
            items = [
                {"name": "Compactado", "password": "senha-secreta"},
                {"name": "Sem senha", "password": ""},
                {"name": "Outro", "password": "segunda-senha"},
            ]
            stored = cofre.tokenize_items(items, key)
            # A lista em memória não é alterada pela gravação.
            self.assertEqual(items[0]["password"], "senha-secreta")
            self.assertTrue(all(cofre.is_encrypted(item["password"]) for item in (stored[0], stored[2])))
            self.assertEqual(stored[1]["password"], "")
            serialized = json.dumps(stored, ensure_ascii=False)
            self.assertNotIn("senha-secreta", serialized)
            self.assertNotIn("segunda-senha", serialized)
            loaded = json.loads(serialized)
            locked, plain = cofre.normalize_items(loaded)
            self.assertTrue(locked)
            self.assertFalse(plain)
            self.assertEqual(loaded[0]["password"], "")
            self.assertTrue(cofre.is_encrypted(loaded[0]["password_enc"]))
            # Enquanto bloqueado, salvar de novo preserva os tokens sem perder dados.
            resaved = cofre.tokenize_items(loaded, None)
            self.assertEqual(resaved[0]["password"], stored[0]["password"])
            self.assertEqual(resaved[1]["password"], "")
            cofre.decrypt_items(loaded, key)
            self.assertEqual(loaded[0]["password"], "senha-secreta")
            self.assertEqual(loaded[2]["password"], "segunda-senha")
            self.assertNotIn("password_enc", loaded[0])
        plain_items = [{"name": "Antigo", "password": "antiga-em-texto"}]
        locked, plain = cofre.normalize_items([dict(item) for item in plain_items])
        self.assertFalse(locked)
        self.assertTrue(plain)
        with self.assertRaises(cofre.VaultLocked):
            cofre.tokenize_items(plain_items, None)

    def test_backup_migration_encrypts_legacy_plaintext(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            key = cofre.create_vault(base / "cofre.json", "Mestra Segura 1.3.1", LOW_PARAMS)
            backup = base / "catalogo-20261217-120000-000001-antes-remover.json"
            backup.write_text(json.dumps([
                {"name": "Legado", "source": "a.zip", "action": "Extrair", "password": "senha-antiga"},
                {"name": "Sem", "source": "b.zip", "action": "Extrair", "password": ""},
            ]), encoding="utf-8")
            self.assertTrue(cofre.encrypt_backup_file(backup, key))
            raw = backup.read_text(encoding="utf-8")
            self.assertNotIn("senha-antiga", raw)
            restored = json.loads(raw)
            self.assertTrue(restored[0]["password"].startswith(cofre.TOKEN_PREFIX))
            self.assertEqual(cofre.decrypt_password(key, restored[0]["password"]), "senha-antiga")
            self.assertFalse(cofre.encrypt_backup_file(backup, key))
            bad = base / "invalido.json"
            bad.write_text("[]", encoding="utf-8")
            self.assertFalse(cofre.encrypt_backup_file(bad, key))


if __name__ == "__main__":
    unittest.main()
