import os, sys, json, queue, threading, subprocess, shutil, datetime, base64, uuid, webbrowser, re, time, ctypes
from pathlib import Path
from runtime_recursos import find_7zip, run_process, spawn_process, open_licenses, self_test
from tutorial_central import TUTORIAL_SECTIONS, TOUR_STEPS, ADVANCED_TUTORIAL_SECTIONS
from textos_130 import TEXTOS_130
from textos_131 import TEXTOS_131
import servicos_130 as services
import perfis_instalacao as perfis
import cripto_senhas as cripto
import icones_aplicativos as icones
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import interface_central as ui
try:
    from PIL import Image, ImageTk, ImageOps
except ImportError:
    Image = ImageTk = ImageOps = None

VERSION = '1.3.3'
OLD_ROOT=Path(os.environ.get('LOCALAPPDATA',str(Path.home())))/'CentralInstalacao'
ROOT=OLD_ROOT.with_name('CentralInstalacaoVisual')
ROOT.mkdir(parents=True,exist_ok=True)
LOGS=ROOT/'logs';LOGS.mkdir(exist_ok=True)
ICONS=ROOT/'icones';ICONS.mkdir(exist_ok=True)
BACKUPS=ROOT/'backups'
MAX_AUTO_BACKUPS=20
CONFIG=ROOT/'catalogo.json';SETTINGS=ROOT/'preferencias.json'
TEMA_FILE=ROOT/'tema.json'
LANG_FILE=ROOT/'idioma.json'
TUTORIAL_FILE=ROOT/'tutorial.json'
INTERFACE_FILE=ROOT/'interface.json'
HISTORY_FILE=ROOT/'historico.json'
KITS_FILE=ROOT/'kits.json'
CATALOG_STATE_FILE=ROOT/'catalogo_ativo.json'
USER_PROFILES_FILE=ROOT/'perfis_instalacao_personalizados.json'
VAULT_FILE=ROOT/'cofre_senhas.json'
MAX_HISTORY=500
ERROR_STATUSES=('Erro','Error')
BUSY_STATUSES=('Processando…','Processing…')
ACTIONS=['Instalar','Extrair','Extrair e instalar']
ARCHIVES=('.zip','.7z','.rar','.tar','.gz','.bz2','.xz')

def write_json(p,data):
    tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8');tmp.replace(p)

# Paletas oficiais fixas (Claro / Escuro), definidas em interface_central.
# As variáveis abaixo continuam disponíveis para os módulos e estilos ttk.
THEME_NAME = 'light'
THEME = ui.PALETTES[THEME_NAME]
BG = PANEL = CARD = HOVER = TEXT = MUTED = BLUE = BORDER = ''

def select_theme(name):
    """Seleciona uma das duas paletas fixas e atualiza os apelidos globais."""
    global THEME_NAME, THEME, BG, PANEL, CARD, HOVER, TEXT, MUTED, BLUE, BORDER
    if name not in ui.PALETTES:
        name = ui.DEFAULT_THEME
    THEME_NAME = name
    THEME = ui.PALETTES[name]
    BG = THEME['bg']; PANEL = THEME['panel']; CARD = THEME['card']; HOVER = THEME['hover']
    TEXT = THEME['text']; MUTED = THEME['muted']; BLUE = THEME['accent']; BORDER = THEME['border']
    return THEME

def system_theme():
    """Lê o modo claro/escuro do Windows; usa o claro quando indisponível."""
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,r'Software\Microsoft\Windows\CurrentVersion\Themes\Personalize') as key:
            value,_ = winreg.QueryValueEx(key,'AppsUseLightTheme')
            return 'light' if value else 'dark'
    except (OSError, ImportError, ValueError, TypeError):
        return ui.DEFAULT_THEME

def load_theme():
    """Carrega o tema oficial salvo; na primeira execução segue o Windows."""
    try:
        data = json.loads(TEMA_FILE.read_text(encoding='utf-8'))
        name = data.get('theme') if isinstance(data,dict) else None
        if name in ui.PALETTES:
            return name
    except (OSError,ValueError,AttributeError,TypeError):
        pass
    return system_theme()

def save_theme(name):
    try:
        write_json(TEMA_FILE,{'theme':name})
        return None
    except OSError as exc:
        return exc

select_theme(load_theme())

def configured_root():
    try:
        s=json.loads(SETTINGS.read_text(encoding='utf-8'))
        if s.get('mode')=='custom' and s.get('path'):return Path(s['path'])
    except (OSError,ValueError,TypeError,AttributeError):pass
    return Path.home()/'ProgramasExtraidos'

def internal(folder,relative):
    root=Path(folder).resolve();p=(root/relative).resolve()
    if not relative or Path(relative).is_absolute() or not p.is_relative_to(root):raise ValueError('Informe um caminho relativo dentro da pasta de extração.')
    return p

def find7z():
    return find_7zip()

def default_description(item):
    ext=Path(item.get('source','')).suffix.lower()
    return item.get('description') or {'Instalar':'Instalador local '+ext,'Extrair':'Pacote portátil / extração','Extrair e instalar':'Descompactar e executar instalador'}.get(item.get('action'),'Pacote local')

def create_shortcuts(item):
    target=internal(item['dest'],item.get('portable',''))
    if not target.is_file() or target.suffix.lower()!='.exe':raise ValueError('Executável portable não encontrado. Confira o caminho relativo.')
    name=''.join('_' if c in '<>:"/\\|?*' or ord(c)<32 else c for c in item['name']).strip().rstrip('.')[:120]
    if not name:raise ValueError('Nome inválido para atalho.')
    data=dict(target=str(target),name=name,desktop=item.get('desktop',False),startmenu=item.get('startmenu',False))
    env=os.environ.copy();env['CENTRAL_SHORTCUT']=json.dumps(data,ensure_ascii=True)
    script=r"""$ErrorActionPreference='Stop'
$d=$env:CENTRAL_SHORTCUT | ConvertFrom-Json
$s=New-Object -ComObject WScript.Shell
$folders=@()
if ($d.desktop) {$folders+=$s.SpecialFolders.Item('Desktop')}
if ($d.startmenu) {$folders+=$s.SpecialFolders.Item('Programs')}
foreach ($folder in $folders) {
 $path=Join-Path $folder ($d.name+'.lnk')
 if (Test-Path -LiteralPath $path) {throw ('Atalho já existe: '+$path)}
}
foreach ($folder in $folders) {
 $link=$s.CreateShortcut((Join-Path $folder ($d.name+'.lnk')))
 $link.TargetPath=$d.target
 $link.WorkingDirectory=[System.IO.Path]::GetDirectoryName($d.target)
 $link.IconLocation=$d.target+',0'
 $link.Save()
}
"""
    encoded=base64.b64encode(script.encode('utf-16le')).decode('ascii')
    ps=Path(os.environ.get('SystemRoot','C:/Windows'))/'System32/WindowsPowerShell/v1.0/powershell.exe'
    r=run_process([str(ps),'-NoProfile','-NonInteractive','-EncodedCommand',encoded],env=env,capture_output=True,creationflags=subprocess.CREATE_NO_WINDOW)
    if r.returncode:raise RuntimeError('Falha criando atalhos. Verifique se já existem: atalhos não são sobrescritos.')

# ================== SISTEMA DE TRADUÇÃO ==================
TRANSLATIONS = {
    'pt': {
        'app_title': 'Central de Instalação',
        'header_title': 'Central de Instalação',
        'header_subtitle': 'Instale, extraia e organize seus programas em um só lugar.',
        'btn_add': '＋  Adicionar',
        'btn_configure': 'Configurar',
        'btn_open_item_folder': 'Pasta do item',
        'btn_open_root_folder': 'Pasta raiz',
        'btn_more_options': 'Mais opções ▾',
        'btn_select_all': 'Selecionar todos',
        'btn_install': '↓   Instalar selecionados',
        'btn_stop': 'Parar após item atual',
        'progress_count': '{done}/{total} concluídos',
        'btn_open_logs': 'Abrir logs',
        'log_title': 'Log de instalação',
        'log_welcome': 'Central de Instalação v{version}  ·  pronta para uso.',
        'status_ready': 'Pronto. Nenhum pacote é executado ao adicioná-lo.',
        'language_label': 'Idioma',
        'theme_label': 'Tema',
        'theme_light': 'Claro',
        'theme_dark': 'Escuro',
        'root_label': 'Pasta raiz',
        'empty_title': 'Seu catálogo está vazio',
        'empty_body': 'Adicione instaladores EXE ou MSI e arquivos compactados para começar.\nNada é executado ao adicionar.',
        'menu_catalog': 'Catálogo',
        'menu_item': 'Item selecionado — {name}',
        'menu_item_none': 'Item selecionado — nenhum',
        'menu_help': 'Ajuda',
        'menu_backup': 'Fazer backup do catálogo…',
        'menu_import': 'Importar backup do catálogo…',
        'menu_restore_backup': 'Restaurar último backup automático…',
        'menu_change_root': 'Alterar pasta raiz…',
        'menu_open_data': 'Abrir pasta de dados do app',
        'menu_open_logs': 'Abrir pasta de logs',
        'menu_create_shortcuts': 'Criar atalhos do item…',
        'menu_remove': 'Remover do catálogo…',
        'menu_about': 'Sobre a Central e licenças…',
        'menu_keyboard_shortcuts': 'Atalhos de teclado',
        'ctx_select_hint': 'Selecione um programa no catálogo',
        'ctx_configure': 'Configurar programa…',
        'ctx_open_item_folder': 'Abrir pasta do item',
        'ctx_reveal_source': 'Abrir local do arquivo de origem',
        'ctx_copy_source': 'Copiar caminho de origem',
        'ctx_create_shortcuts': 'Criar atalhos do item…',
        'ctx_move_up': 'Mover para cima',
        'ctx_move_down': 'Mover para baixo',
        'ctx_remove': 'Remover do catálogo…',
        'btn_undo_remove': 'Desfazer',
        'btn_open_folder': 'Abrir pasta',
        'btn_close': 'Fechar',
        'msg_backup_saved': 'Backup do catálogo salvo: {name}.',
        'msg_auto_backup_error_title': 'Backup automático',
        'msg_auto_backup_error': 'Não foi possível criar o backup automático. A operação foi cancelada para proteger o catálogo.\n{exc}',
        'msg_restore_backup_title': 'Restaurar backup automático',
        'msg_restore_backup_none': 'Nenhum backup automático foi encontrado.',
        'msg_restore_backup_confirm': 'Restaurar o backup automático de {when}?\n\n{path}\n\nO catálogo atual será substituído. Uma cópia do catálogo atual será salva antes.',
        'msg_restore_backup_error_title': 'Erro ao restaurar backup',
        'msg_restore_backup_invalid': 'Não foi possível restaurar o backup:\n{exc}',
        'msg_restore_backup_done': 'Backup automático de {when} restaurado.',
        'msg_item_removed': '“{name}” foi removido do catálogo.',
        'msg_item_restored': '“{name}” foi restaurado ao catálogo.',
        'msg_item_saved': 'Configuração de “{name}” salva.',
        'msg_moved_up': '“{name}” foi movido para cima.',
        'msg_moved_down': '“{name}” foi movido para baixo.',
        'msg_source_copied': 'Caminho de origem copiado para a área de transferência.',
        'msg_source_opened': 'Local do arquivo de origem aberto.',
        'msg_source_folder_opened': 'A pasta de origem foi aberta; o arquivo não existe mais.',
        'msg_source_title': 'Arquivo de origem',
        'msg_source_missing': 'O arquivo de origem não existe mais:\n{path}',
        'msg_item_folder_opened': 'Pasta do item aberta.',
        'msg_root_opened': 'Pasta raiz aberta.',
        'msg_root_changed': 'Pasta raiz alterada.',
        'msg_logs_opened': 'Pasta de logs aberta.',
        'msg_data_opened': 'Pasta de dados do app aberta.',
        'dlg_backup_save_title': 'Salvar backup do catálogo',
        'dlg_import_open_title': 'Selecionar arquivo de backup do catálogo',
        'dlg_choose_root_title': 'Pasta raiz',
        'filetype_json': 'Arquivo JSON',
        'help_window_title': 'Atalhos de teclado',
        'help_intro': 'Use o teclado para agilizar as tarefas mais comuns.',
        'help_backup': 'Fazer backup do catálogo',
        'help_import': 'Importar backup do catálogo',
        'help_logs': 'Abrir pasta de logs',
        'help_configure': 'Configurar item selecionado',
        'help_remove': 'Remover item selecionado (com confirmação)',
        'help_undo': 'Desfazer a última remoção',
        'help_more': 'Abrir o menu Mais opções',
        'help_this': 'Abrir esta janela de atalhos',
        'help_section_mouse': 'Mouse',
        'help_mouse_context': 'Clique com o botão direito em um cartão para abrir o menu do item.',
        'help_mouse_double': 'Dê um duplo clique em um cartão para configurar o programa.',
        'about_window_title': 'Sobre a Central de Instalação',
        'about_version_label': 'Versão',
        'about_license_label': 'Licença',
        'about_ai_note': 'Desenvolvido com o auxílio de inteligência artificial.',
        'about_repo': 'Repositório no GitHub',
        'about_issues': 'Relatar problema',
        'about_copy_diag': 'Copiar diagnóstico',
        'about_third_party': 'Licenças de terceiros',
        'about_copied': 'Informações copiadas para a área de transferência.',
        'card_exe': 'EXE',
        'card_msi': 'MSI',
        'card_zip': 'ZIP',
        'status_ready_short': 'Pronto',
        'status_processing': 'Processando…',
        'status_error': 'Erro',
        'selection_info': '{sel} de {total} programa(s) marcado(s)',
        'queue_finished': 'Fila encerrada. Confira resultados e logs.',
        'msg_select_item': 'Clique no nome/cartão de um programa ou use sua engrenagem.',
        'msg_select_item_title': 'Selecionar item',
        'msg_no_selection': 'Marque ao menos um programa.',
        'msg_no_selection_title': 'Seleção',
        'msg_confirm_run': 'Instaladores modificam o sistema. Execute somente arquivos confiáveis. Continuar?',
        'msg_confirm_run_title': 'Confirmar execução',
        'msg_processing': 'Use Parar após item atual e aguarde o processo terminar.',
        'msg_processing_title': 'Processando',
        'msg_backup_ok': 'Catálogo copiado com sucesso para:\n{path}',
        'msg_backup_title': 'Backup',
        'msg_backup_error': 'Não foi possível salvar o backup:\n{exc}',
        'msg_backup_error_title': 'Erro no backup',
        'msg_import_invalid': 'Arquivo inválido ou corrompido:\n{exc}',
        'msg_import_error_title': 'Erro na importação',
        'msg_import_question': 'Deseja MESCLAR os itens do backup com o seu catálogo atual?\n\nSim = Mesclar (adiciona os novos, mantém os existentes)\nNão = Substituir (apaga o atual e usa apenas os do backup)\nCancelar = Cancelar a importação\n\nAtenção: os caminhos dos arquivos são copiados do backup e podem não existir neste computador. Revise os itens importados.',
        'msg_import_title': 'Importar Catálogo',
        'msg_import_merged': 'Importação concluída. {count} novo(s) item(ns) foram adicionados ao catálogo.',
        'msg_import_replaced': 'Catálogo substituído com sucesso.',
        'msg_import_confirm_title': 'Confirmar Substituição',
        'msg_import_confirm': 'Tem certeza? O catálogo atual será substituído permanentemente pelo do backup.',
        'msg_catalog_copy_question': 'Esta prévia usa um catálogo separado. Copiar os programas e preferências da versão anterior?\n\nO catálogo anterior não será alterado. Arquivos instalados/extraídos continuam nos mesmos locais.',
        'msg_catalog_copy_title': 'Copiar catálogo existente?',
        'msg_catalog_invalid': 'Não foi possível carregar. Uma cópia foi preservada.\n{exc}',
        'msg_catalog_error_title': 'Catálogo',
        'msg_shortcuts_config': 'Configure o executável portable e os locais dos atalhos primeiro.',
        'msg_shortcuts_title': 'Atalhos',
        'msg_shortcuts_confirm': 'Criar os atalhos configurados para {name}?',
        'msg_shortcuts_ok': 'Atalhos criados. Para fixar: Iniciar > Todos > programa > botão direito > Fixar em Iniciar.',
        'msg_root_question': 'Usar a pasta padrão deste usuário?\n\n{path}\n\nSim = padrão\nNão = escolher outra\nCancelar = manter: {current}',
        'msg_root_title': 'Pasta de extração',
        'msg_update_dest_question': '{count} item(ns) usam a raiz anterior. Atualizar os destinos cadastrados?\n\nIsso NÃO move arquivos nem corrige atalhos. Escolha Não para manter os programas onde estão.',
        'msg_update_dest_title': 'Atualizar destinos?',
        'msg_remove_confirm': 'Remover {name} do catálogo?\nNenhum instalador ou pasta extraída será apagado.',
        'msg_remove_title': 'Remover',
        'msg_dest_not_exists': 'A pasta de extração ainda não existe.',
        'msg_dest_title': 'Destino',
        'msg_format_unsupported': 'Formato não suportado: {name}',
        'msg_format_title': 'Formato',
        'msg_edit_title': 'Configurar programa',
        'msg_edit_window': 'Configurar — {name}',
        'edit_subtitle': 'Ajuste os dados do pacote e as opções de execução.',
        'field_name': 'Nome',
        'field_description': 'Descrição (opcional)',
        'field_source': 'Arquivo de origem',
        'field_action': 'Ação',
        'field_dest': 'Destino da extração',
        'field_inner': 'Instalador interno relativo',
        'field_args': 'Argumentos EXE/MSI',
        'field_portable': 'Executável portable relativo',
        'field_icon': 'Ícone PNG/JPG (opcional)',
        'field_password': 'Senha do compactado',
        'field_show_password': 'Mostrar',
        'field_silent': 'MSI silencioso (EXE usa os argumentos acima)',
        'field_desktop': 'Criar atalho na área de trabalho',
        'field_startmenu': 'Adicionar à lista do Iniciar (não fixa nos favoritos)',
        'field_hint': 'Caminho interno relativo: PastaDoPrograma\\programa.exe\nDestino é de extração, não o local de instalação do EXE/MSI.\nSenha protegida por AES-256-GCM + Argon2id; exige o cofre desbloqueado.\nÍcone personalizado tem prioridade sobre o ícone automático; descrição é opcional.\nArquivos extraídos existentes são ignorados. Use pasta vazia após falha parcial.',
        'btn_choose': 'Escolher',
        'btn_choose_exe': 'Escolher EXE',
        'btn_clear': 'Limpar',
        'btn_cancel': 'Cancelar',
        'btn_save': 'Salvar configuração',
        'msg_edit_invalid': 'Confira o nome e o arquivo de origem.',
        'msg_edit_format': 'Formato de origem não suportado.',
        'msg_edit_action': 'Ação inválida.',
        'msg_edit_dest_required': 'Informe a pasta de extração.',
        'msg_edit_shortcut_install': 'Atalhos portáteis exigem ação de extração.',
        'msg_edit_portable_exe': 'Informe um executável portable .exe.',
        'msg_edit_pillow': 'Instale Pillow para carregar PNG/JPG.',
        'msg_edit_image_format': 'Escolha uma imagem PNG ou JPG.',
        'msg_edit_title_error': 'Configuração',
        'msg_portable_error': 'Selecione um EXE dentro da pasta de extração.',
        'msg_pillow_info': 'Instale Pillow com Preparar_imagens.bat, feche e reabra o programa.',
        'log_scale_none': 'Não foi possível consultar a escala do monitor. Mantida a escala natural; reinício automático indisponível.',
        'log_scale_info': 'Escala do monitor: {actual}%. Referência máxima do conteúdo: {max}%.',
        'log_scale_changed': 'Escala alterada. Reinício do aplicativo aguardando fim da fila e fechamento das configurações.',
        'log_restart_fail': 'Não foi possível reiniciar: {exc}',
        'install_starting': 'Iniciando: {name}',
        'install_msi_silent': 'Iniciando MSI em modo silencioso.',
        'install_msi_passive': 'Iniciando MSI em modo passivo (com progresso).',
        'install_msi_log': 'Log detalhado MSI: {path}',
        'install_exe_args': 'Iniciando EXE com os argumentos cadastrados.',
        'install_exe_noargs': 'Iniciando EXE sem argumentos; pode abrir o assistente normal.',
        'install_msi_done': 'Instalação MSI concluída (código 0)',
        'install_exe_done': 'EXE encerrado com sucesso (0); confirme o programa instalado',
        'install_msi_reboot_pending': 'Instalado; reinício pendente (3010)',
        'install_msi_reboot_started': 'Instalado; reinício iniciado (1641)',
        'install_waiting': 'Aguardando o instalador encerrar… {s}s decorridos (não é porcentagem de progresso).',
        'install_finished': 'Processo terminou em {s:.1f}s; código de saída {code}.',
        'install_msi_stage': 'MSI: {stage}…',
        'extract_done': 'Extração concluída: {path}',
        'extract_error': '7-Zip retornou {code}. Confira a senha e o log.',
        'shortcuts_created': 'Atalhos criados para {name}',
        'shortcut_failed': 'AVISO de atalho: {exc}',
        'error_prefix': 'ERRO — {exc}',
        'theme_saved_error': 'Tema aplicado, mas não foi possível salvar: {exc}',
        'theme_saved_error_title': 'Tema',
        'lang_saved_error': 'Idioma alterado, mas não foi possível salvar: {exc}',
        'lang_saved_error_title': 'Idioma',
        'menu_tutorial': 'Tutorial da Central…',
        'tutorial_window_title': 'Tutorial da Central',
        'tutorial_subtitle': 'Um guia completo para usar a Central de Instalação do início ao fim.',
        'tutorial_question_first': 'Quer fazer um tutorial guiado pela ferramenta agora?',
        'tutorial_question_again': 'Quer rever o tutorial guiado pela ferramenta agora?',
        'tutorial_question_hint': 'O tutorial guiado destaca cada parte da janela e explica os próximos passos. Você pode revê-lo depois em Mais opções → Ajuda → Tutorial da Central.',
        'tutorial_btn_start': 'Fazer tutorial pela ferramenta',
        'tutorial_btn_no': 'Agora não',
        'tutorial_seen_error_title': 'Preferência do tutorial',
        'tutorial_saved_error': 'Não foi possível salvar a preferência do tutorial: {exc}',
        'help_btn_tutorial': 'Abrir tutorial completo',
        'tour_window_title': 'Tutorial guiado',
        'tour_step': 'Passo {current} de {total}',
        'tour_btn_prev': 'Anterior',
        'tour_btn_next': 'Próximo',
        'tour_btn_done': 'Concluir',
        'tour_btn_exit': 'Sair do tutorial',
        'tour_keys_hint': 'Use ← → para navegar · Esc para sair',
        'tour_finished': 'Tutorial guiado concluído. Bom proveito!',
        'tour_closed': 'Tutorial guiado encerrado. Você pode reabri-lo em Mais opções → Ajuda → Tutorial da Central.',
    },
    'en': {
        'app_title': 'Installation Center',
        'header_title': 'Installation Center',
        'header_subtitle': 'Install, extract and organize your programs in one place.',
        'btn_add': '＋  Add',
        'btn_configure': 'Configure',
        'btn_open_item_folder': 'Item folder',
        'btn_open_root_folder': 'Root folder',
        'btn_more_options': 'More options ▾',
        'btn_select_all': 'Select all',
        'btn_install': '↓   Install Selected',
        'btn_stop': 'Stop after current item',
        'progress_count': '{done}/{total} completed',
        'btn_open_logs': 'Open logs',
        'log_title': 'Installation log',
        'log_welcome': 'Installation Center v{version}  ·  ready to use.',
        'status_ready': 'Ready. No package is executed when added.',
        'language_label': 'Language',
        'theme_label': 'Theme',
        'theme_light': 'Light',
        'theme_dark': 'Dark',
        'root_label': 'Root folder',
        'empty_title': 'Your catalog is empty',
        'empty_body': 'Add EXE or MSI installers and compressed files to get started.\nNothing runs when you add them.',
        'menu_catalog': 'Catalog',
        'menu_item': 'Selected item — {name}',
        'menu_item_none': 'Selected item — none',
        'menu_help': 'Help',
        'menu_backup': 'Back up the catalog…',
        'menu_import': 'Import catalog backup…',
        'menu_restore_backup': 'Restore latest automatic backup…',
        'menu_change_root': 'Change root folder…',
        'menu_open_data': 'Open app data folder',
        'menu_open_logs': 'Open logs folder',
        'menu_create_shortcuts': 'Create item shortcuts…',
        'menu_remove': 'Remove from catalog…',
        'menu_about': 'About Installation Center and licenses…',
        'menu_keyboard_shortcuts': 'Keyboard shortcuts',
        'ctx_select_hint': 'Select a program in the catalog',
        'ctx_configure': 'Configure program…',
        'ctx_open_item_folder': 'Open item folder',
        'ctx_reveal_source': 'Show source file location',
        'ctx_copy_source': 'Copy source path',
        'ctx_create_shortcuts': 'Create item shortcuts…',
        'ctx_move_up': 'Move up',
        'ctx_move_down': 'Move down',
        'ctx_remove': 'Remove from catalog…',
        'btn_undo_remove': 'Undo',
        'btn_open_folder': 'Open folder',
        'btn_close': 'Close',
        'msg_backup_saved': 'Catalog backup saved: {name}.',
        'msg_auto_backup_error_title': 'Automatic backup',
        'msg_auto_backup_error': 'Could not create the automatic backup. The operation was canceled to protect the catalog.\n{exc}',
        'msg_restore_backup_title': 'Restore automatic backup',
        'msg_restore_backup_none': 'No automatic backup was found.',
        'msg_restore_backup_confirm': 'Restore the automatic backup from {when}?\n\n{path}\n\nThe current catalog will be replaced. A copy of the current catalog will be saved first.',
        'msg_restore_backup_error_title': 'Backup restore error',
        'msg_restore_backup_invalid': 'Could not restore the backup:\n{exc}',
        'msg_restore_backup_done': 'Automatic backup from {when} restored.',
        'msg_item_removed': '“{name}” was removed from the catalog.',
        'msg_item_restored': '“{name}” was restored to the catalog.',
        'msg_item_saved': 'Settings for “{name}” saved.',
        'msg_moved_up': '“{name}” moved up.',
        'msg_moved_down': '“{name}” moved down.',
        'msg_source_copied': 'Source path copied to the clipboard.',
        'msg_source_opened': 'Source file location opened.',
        'msg_source_folder_opened': 'The source folder was opened; the file no longer exists.',
        'msg_source_title': 'Source file',
        'msg_source_missing': 'The source file no longer exists:\n{path}',
        'msg_item_folder_opened': 'Item folder opened.',
        'msg_root_opened': 'Root folder opened.',
        'msg_root_changed': 'Root folder changed.',
        'msg_logs_opened': 'Logs folder opened.',
        'msg_data_opened': 'App data folder opened.',
        'dlg_backup_save_title': 'Save catalog backup',
        'dlg_import_open_title': 'Select catalog backup file',
        'dlg_choose_root_title': 'Root folder',
        'filetype_json': 'JSON file',
        'help_window_title': 'Keyboard shortcuts',
        'help_intro': 'Use the keyboard to speed up common tasks.',
        'help_backup': 'Back up the catalog',
        'help_import': 'Import catalog backup',
        'help_logs': 'Open logs folder',
        'help_configure': 'Configure selected item',
        'help_remove': 'Remove selected item (with confirmation)',
        'help_undo': 'Undo the last removal',
        'help_more': 'Open the More options menu',
        'help_this': 'Open this shortcuts window',
        'help_section_mouse': 'Mouse',
        'help_mouse_context': 'Right-click a card to open the item menu.',
        'help_mouse_double': 'Double-click a card to configure the program.',
        'about_window_title': 'About Installation Center',
        'about_version_label': 'Version',
        'about_license_label': 'License',
        'about_ai_note': 'Developed with the assistance of artificial intelligence.',
        'about_repo': 'GitHub repository',
        'about_issues': 'Report an issue',
        'about_copy_diag': 'Copy diagnostics',
        'about_third_party': 'Third-party licenses',
        'about_copied': 'Information copied to the clipboard.',
        'card_exe': 'EXE',
        'card_msi': 'MSI',
        'card_zip': 'ZIP',
        'status_ready_short': 'Ready',
        'status_processing': 'Processing…',
        'status_error': 'Error',
        'selection_info': '{sel} of {total} program(s) selected',
        'queue_finished': 'Queue finished. Check results and logs.',
        'msg_select_item': 'Click a program name/card or use its gear icon.',
        'msg_select_item_title': 'Select item',
        'msg_no_selection': 'Select at least one program.',
        'msg_no_selection_title': 'Selection',
        'msg_confirm_run': 'Installers modify the system. Only run trusted files. Continue?',
        'msg_confirm_run_title': 'Confirm execution',
        'msg_processing': 'Use Stop after current item and wait for the process to finish.',
        'msg_processing_title': 'Processing',
        'msg_backup_ok': 'Catalog successfully copied to:\n{path}',
        'msg_backup_title': 'Backup',
        'msg_backup_error': 'Could not save backup:\n{exc}',
        'msg_backup_error_title': 'Backup error',
        'msg_import_invalid': 'Invalid or corrupted file:\n{exc}',
        'msg_import_error_title': 'Import error',
        'msg_import_question': 'Do you want to MERGE backup items with your current catalog?\n\nYes = Merge (adds new, keeps existing)\nNo = Replace (deletes current, uses only backup)\nCancel = Cancel import\n\nWarning: file paths are copied from the backup and may not exist on this computer. Review the imported items.',
        'msg_import_title': 'Import Catalog',
        'msg_import_merged': 'Import complete. {count} new item(s) added to catalog.',
        'msg_import_replaced': 'Catalog replaced successfully.',
        'msg_import_confirm_title': 'Confirm Replacement',
        'msg_import_confirm': 'Are you sure? The current catalog will be permanently replaced by the backup.',
        'msg_catalog_copy_question': 'This preview uses a separate catalog. Copy programs and preferences from the previous version?\n\nThe old catalog will not be changed. Installed/extracted files remain in the same locations.',
        'msg_catalog_copy_title': 'Copy existing catalog?',
        'msg_catalog_invalid': 'Could not load. A copy has been preserved.\n{exc}',
        'msg_catalog_error_title': 'Catalog',
        'msg_shortcuts_config': 'Configure the portable executable and shortcut locations first.',
        'msg_shortcuts_title': 'Shortcuts',
        'msg_shortcuts_confirm': 'Create configured shortcuts for {name}?',
        'msg_shortcuts_ok': 'Shortcuts created. To pin: Start > All > program > right click > Pin to Start.',
        'msg_root_question': 'Use this user\'s default folder?\n\n{path}\n\nYes = default\nNo = choose another\nCancel = keep: {current}',
        'msg_root_title': 'Extraction folder',
        'msg_update_dest_question': '{count} item(s) use the previous root. Update registered destinations?\n\nThis does NOT move files or fix shortcuts. Choose No to keep programs where they are.',
        'msg_update_dest_title': 'Update destinations?',
        'msg_remove_confirm': 'Remove {name} from catalog?\nNo installer or extracted folder will be deleted.',
        'msg_remove_title': 'Remove',
        'msg_dest_not_exists': 'The extraction folder does not exist yet.',
        'msg_dest_title': 'Destination',
        'msg_format_unsupported': 'Unsupported format: {name}',
        'msg_format_title': 'Format',
        'msg_edit_title': 'Configure program',
        'msg_edit_window': 'Configure — {name}',
        'edit_subtitle': 'Adjust the package details and execution options.',
        'field_name': 'Name',
        'field_description': 'Description (optional)',
        'field_source': 'Source file',
        'field_action': 'Action',
        'field_dest': 'Extraction destination',
        'field_inner': 'Relative internal installer',
        'field_args': 'EXE/MSI arguments',
        'field_portable': 'Relative portable executable',
        'field_icon': 'PNG/JPG icon (optional)',
        'field_password': 'Archive password',
        'field_show_password': 'Show',
        'field_silent': 'Silent MSI (EXE uses arguments above)',
        'field_desktop': 'Create desktop shortcut',
        'field_startmenu': 'Add to Start app list (not pinned)',
        'field_hint': 'Relative internal path: ProgramFolder\\program.exe\nDestination is for extraction, not the EXE/MSI install location.\nPassword protected by AES-256-GCM + Argon2id; requires the vault unlocked.\nA custom icon takes priority over the automatic icon; description is optional.\nExisting extracted files are ignored. Use an empty folder after partial failure.',
        'btn_choose': 'Choose',
        'btn_choose_exe': 'Choose EXE',
        'btn_clear': 'Clear',
        'btn_cancel': 'Cancel',
        'btn_save': 'Save configuration',
        'msg_edit_invalid': 'Check the name and source file.',
        'msg_edit_format': 'Unsupported source format.',
        'msg_edit_action': 'Invalid action.',
        'msg_edit_dest_required': 'Enter the extraction folder.',
        'msg_edit_shortcut_install': 'Portable shortcuts require an extraction action.',
        'msg_edit_portable_exe': 'Enter a portable .exe executable.',
        'msg_edit_pillow': 'Install Pillow to load PNG/JPG.',
        'msg_edit_image_format': 'Choose a PNG or JPG image.',
        'msg_edit_title_error': 'Configuration',
        'msg_portable_error': 'Select an EXE inside the extraction folder.',
        'msg_pillow_info': 'Install Pillow with Preparar_imagens.bat, close and reopen the program.',
        'log_scale_none': 'Could not query monitor scale. Natural scale kept; auto-restart unavailable.',
        'log_scale_info': 'Monitor scale: {actual}%. Maximum content reference: {max}%.',
        'log_scale_changed': 'Scale changed. App restart waiting for queue end and settings closure.',
        'log_restart_fail': 'Could not restart: {exc}',
        'install_starting': 'Starting: {name}',
        'install_msi_silent': 'Starting MSI in silent mode.',
        'install_msi_passive': 'Starting MSI in passive mode (with progress).',
        'install_msi_log': 'Detailed MSI log: {path}',
        'install_exe_args': 'Starting EXE with configured arguments.',
        'install_exe_noargs': 'Starting EXE without arguments; may open normal wizard.',
        'install_msi_done': 'MSI installation completed (code 0)',
        'install_exe_done': 'EXE ended successfully (0); confirm the program is installed',
        'install_msi_reboot_pending': 'Installed; reboot pending (3010)',
        'install_msi_reboot_started': 'Installed; reboot started (1641)',
        'install_waiting': 'Waiting for installer to finish… {s}s elapsed (not a progress percentage).',
        'install_finished': 'Process finished in {s:.1f}s; exit code {code}.',
        'install_msi_stage': 'MSI: {stage}…',
        'extract_done': 'Extraction completed: {path}',
        'extract_error': '7-Zip returned {code}. Check password and log.',
        'shortcuts_created': 'Shortcuts created for {name}',
        'shortcut_failed': 'Shortcut WARNING: {exc}',
        'error_prefix': 'ERROR — {exc}',
        'theme_saved_error': 'Theme applied, but could not save: {exc}',
        'theme_saved_error_title': 'Theme',
        'lang_saved_error': 'Language changed, but could not save: {exc}',
        'lang_saved_error_title': 'Language',
        'menu_tutorial': 'Installation Center tutorial…',
        'tutorial_window_title': 'Installation Center tutorial',
        'tutorial_subtitle': 'A complete guide to using Installation Center from start to finish.',
        'tutorial_question_first': 'Would you like a guided tutorial through the tool now?',
        'tutorial_question_again': 'Would you like to take the guided tutorial through the tool again?',
        'tutorial_question_hint': 'The guided tutorial highlights each part of the window and explains the next steps. You can reopen it later from More options → Help → Installation Center tutorial.',
        'tutorial_btn_start': 'Take the guided tutorial',
        'tutorial_btn_no': 'Not now',
        'tutorial_seen_error_title': 'Tutorial preference',
        'tutorial_saved_error': 'Could not save the tutorial preference: {exc}',
        'help_btn_tutorial': 'Open full tutorial',
        'tour_window_title': 'Guided tutorial',
        'tour_step': 'Step {current} of {total}',
        'tour_btn_prev': 'Back',
        'tour_btn_next': 'Next',
        'tour_btn_done': 'Finish',
        'tour_btn_exit': 'Exit tutorial',
        'tour_keys_hint': 'Use ← → to navigate · Esc to exit',
        'tour_finished': 'Guided tutorial completed. Enjoy!',
        'tour_closed': 'Guided tutorial closed. You can reopen it from More options → Help → Installation Center tutorial.',
    }
}

for _lang,_extra in TEXTOS_130.items():
    TRANSLATIONS.setdefault(_lang,{}).update(_extra)
for _lang,_extra in TEXTOS_131.items():
    TRANSLATIONS.setdefault(_lang,{}).update(_extra)

def _load_language():
    try:
        data = json.loads(LANG_FILE.read_text(encoding='utf-8'))
        lang = data.get('lang', 'pt')
        if lang in ('pt', 'en'):
            return lang
    except (OSError, ValueError, AttributeError):
        pass
    return 'pt'

def _save_language(lang):
    try:
        write_json(LANG_FILE, {'lang': lang})
    except OSError as exc:
        return exc
    return None

def tutorial_welcome_seen():
    try:
        data = json.loads(TUTORIAL_FILE.read_text(encoding='utf-8'))
        return isinstance(data, dict) and bool(data.get('welcome_seen'))
    except (OSError, ValueError, TypeError, AttributeError):
        return False

def mark_tutorial_welcome_seen():
    try:
        write_json(TUTORIAL_FILE, {'welcome_seen': True, 'version': VERSION})
    except OSError as exc:
        return exc
    return None

def load_interface_prefs():
    prefs={'mode':'basic','view':'cards','sort':'manual'}
    try:
        data=json.loads(INTERFACE_FILE.read_text(encoding='utf-8'))
        if isinstance(data,dict):
            if data.get('mode') in ('basic','advanced'):prefs['mode']=data['mode']
            if data.get('view') in ('cards','compact'):prefs['view']=data['view']
            if data.get('sort') in ('manual','name','status','type'):prefs['sort']=data['sort']
    except (OSError,ValueError,TypeError,AttributeError):
        pass
    return prefs

def save_interface_prefs(prefs):
    try:
        write_json(INTERFACE_FILE,prefs)
        return None
    except OSError as exc:
        return exc

def load_history():
    try:
        data=json.loads(HISTORY_FILE.read_text(encoding='utf-8'))
        return [r for r in data if isinstance(r,dict)] if isinstance(data,list) else []
    except (OSError,ValueError,TypeError,AttributeError):
        return []

def save_history(records):
    try:
        write_json(HISTORY_FILE,list(records)[-MAX_HISTORY:])
        return None
    except (OSError,TypeError,ValueError) as exc:
        return exc

def load_kits():
    try:
        data=json.loads(KITS_FILE.read_text(encoding='utf-8'))
        items=data.get('kits') if isinstance(data,dict) else data
        return [k for k in items if isinstance(k,dict) and isinstance(k.get('name'),str) and isinstance(k.get('sources'),list)] if isinstance(items,list) else []
    except (OSError,ValueError,TypeError,AttributeError):
        return []

def save_kits(kits):
    try:
        write_json(KITS_FILE,{'kits':kits})
        return None
    except (OSError,TypeError,ValueError) as exc:
        return exc

def load_active_catalog():
    try:
        data=json.loads(CATALOG_STATE_FILE.read_text(encoding='utf-8'))
        if isinstance(data,dict) and data.get('path'):return Path(data['path'])
    except (OSError,ValueError,TypeError,AttributeError):
        pass
    return CONFIG

def save_active_catalog(path):
    try:
        write_json(CATALOG_STATE_FILE,{'path':str(path)})
        return None
    except OSError as exc:
        return exc

CURRENT_LANG = _load_language()

def tr(key, **kwargs):
    text = TRANSLATIONS.get(CURRENT_LANG, {}).get(key) or TRANSLATIONS['pt'].get(key) or key
    if kwargs:
        try:
            return text.format(**kwargs)
        except (KeyError, IndexError):
            return text
    return text

def action_label(action):
    return tr({'Instalar':'action_install','Extrair':'action_extract','Extrair e instalar':'action_extract_install'}.get(action,'action_install'))

def tutorial_sections(advanced=False):
    source=ADVANCED_TUTORIAL_SECTIONS if advanced else TUTORIAL_SECTIONS
    return source.get(CURRENT_LANG) or source['pt']

def advanced_tutorial_sections():
    return tutorial_sections(advanced=True)

def tour_steps():
    return TOUR_STEPS.get(CURRENT_LANG) or TOUR_STEPS['pt']

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self._setup_scale_limit()
        self.geometry('1160x920')
        self.minsize(760,560)
        self.fonts=ui.resolve_fonts(self)
        select_theme(load_theme())
        self.configure(bg=BG)
        self._apply_window_icon()
        self.busy=False
        self.items=[]
        self.active=None
        self.events=queue.Queue()
        self.stop=threading.Event()
        self.controls=[]
        self.checks=[]
        self.images={}
        prefs=load_interface_prefs()
        self.interface_mode=prefs['mode']
        self.view_mode=prefs['view']
        self.sort_mode=prefs['sort']
        self.active_filter='all'
        self.search_text=''
        self._search_job=None
        self.catalog_path=load_active_catalog()
        self._last_exit_code=None
        self._run_id=None
        self._run_failed_keys=set()
        self._update_check_result=None
        self._vault_key=None
        self._vault_dialog=None
        self._tutorial_lock_job=None
        self._tutorial_geometry=None
        self._main_lock_attributes={}
        self._tutorial_window=None
        self._tour_window=None
        self._tour_highlights=[]
        self._tour_steps_list=[]
        self._tour_index=0
        self._tour_track_job=None
        self._tour_geometry=None
        self._tour_lock_after=None
        self._tour_highlight_signature=None
        self._tutorial_welcome_checked=False
        self._log_lines=[]
        self._last_removed=None
        self._status_action=None
        self.columns=2
        self.logfile=LOGS/(datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')+'.log')
        self.base=configured_root()
        self.setup_styles()
        self._rebuild_ui()
        self.load_catalog()
        self.refresh()
        self.protocol('WM_DELETE_WINDOW',self.close)
        self._bind_shortcuts()
        self.bind('<Configure>',self._queue_layout,add='+')
        self.after(100,self.poll)
        self.after(120,self._fit_readable_window)
        self.after(1800,self._watch_scale_changes)
        self._tutorial_after_id=self.after(700,self._maybe_show_first_run_tutorial)
        self.after(950,self._vault_startup_check)

    def _apply_window_icon(self):
        base=Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parent))
        icon=base/'assets'/'central.ico'
        try:
            if icon.is_file():self.iconbitmap(default=str(icon))
        except (OSError,tk.TclError):
            pass

    def _style_titlebar(self,window=None):
        """Aplica as cores do tema à barra de título nativa (janela ou diálogo)."""
        if sys.platform!='win32':return
        try:
            import ctypes
            from ctypes import wintypes
            window=window or self
            user32=ctypes.WinDLL('user32',use_last_error=True)
            user32.GetParent.argtypes=[wintypes.HWND];user32.GetParent.restype=wintypes.HWND
            hwnd=user32.GetParent(window.winfo_id()) or window.winfo_id()
            value=ctypes.c_int(1 if THEME_NAME=='dark' else 0)
            dwmapi=ctypes.WinDLL('dwmapi',use_last_error=True)
            dwmapi.DwmSetWindowAttribute.argtypes=[wintypes.HWND,wintypes.DWORD,ctypes.c_void_p,wintypes.DWORD]
            dwmapi.DwmSetWindowAttribute.restype=ctypes.c_long
            for attribute in (20,19):
                if dwmapi.DwmSetWindowAttribute(hwnd,attribute,ctypes.byref(value),ctypes.sizeof(value))==0:break
            def colorref(name):
                digits=THEME[name].lstrip('#')
                red,green,blue=(int(digits[i:i+2],16) for i in (0,2,4))
                return red|(green<<8)|(blue<<16)
            for attribute,key in ((35,'bg'),(36,'text'),(34,'border')):
                color=ctypes.c_uint(colorref(key))
                dwmapi.DwmSetWindowAttribute(hwnd,attribute,ctypes.byref(color),ctypes.sizeof(color))
            user32.SetWindowPos.argtypes=[wintypes.HWND,wintypes.HWND,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_int,wintypes.UINT]
            user32.SetWindowPos(hwnd,None,0,0,0,0,0x0002|0x0001|0x0004|0x0020|0x0010)
        except (OSError,AttributeError,TypeError,ValueError):
            pass

    def _style_dialog(self,window):
        """Tenta aplicar o tema após o diálogo existir como janela nativa."""
        self._style_titlebar(window)
        window.after(80,lambda:self._style_titlebar(window) if window.winfo_exists() else None)

    def _init_preferences(self,header):
        """Idioma e tema ficam no canto superior direito, em dois seletores fixos."""
        fonts=self.fonts;tokens=THEME
        selector=tk.Frame(header,bg=BG)
        selector.pack(side='right',anchor='ne',padx=(16,0),pady=2)
        lang_row=tk.Frame(selector,bg=BG)
        lang_row.pack(anchor='e',pady=(0,6))
        tk.Label(lang_row,text=tr('language_label'),bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',9)).pack(side='left',padx=(0,8))
        self._lang_selector=ui.SegmentedToggle(
            lang_row,[('pt','PT'),('en','EN')],CURRENT_LANG,self._choose_language,
            tokens=tokens,font=ui.font_tuple(fonts,'ui',9),bg=BG,
        )
        self._lang_selector.pack(side='left')
        theme_row=tk.Frame(selector,bg=BG)
        theme_row.pack(anchor='e')
        tk.Label(theme_row,text=tr('theme_label'),bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',9)).pack(side='left',padx=(0,8))
        self._theme_selector=ui.SegmentedToggle(
            theme_row,[('light',tr('theme_light')),('dark',tr('theme_dark'))],
            THEME_NAME,self._choose_theme,tokens=tokens,
            font=ui.font_tuple(fonts,'ui',9),bg=BG,
        )
        self._theme_selector.pack(side='left')
        interface_row=tk.Frame(selector,bg=BG)
        interface_row.pack(anchor='e',pady=(6,0))
        tk.Label(interface_row,text=tr('interface_label'),bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',9)).pack(side='left',padx=(0,8))
        self._interface_selector=ui.SegmentedToggle(
            interface_row,[('basic',tr('interface_basic')),('advanced',tr('interface_advanced'))],
            self.interface_mode,self._choose_interface,tokens=tokens,
            font=ui.font_tuple(fonts,'ui',9),bg=BG,
        )
        self._interface_selector.pack(side='left')
        self._attach_tooltip(self._lang_selector,tr('tooltip_lang'))
        self._attach_tooltip(self._theme_selector,tr('tooltip_theme'))
        self._attach_tooltip(self._interface_selector,tr('tooltip_interface'))

    def _attach_tooltip(self,widget,text):
        state={'win':None,'job':None}
        def show():
            state['job']=None
            if not widget.winfo_exists():return
            x=widget.winfo_rootx()+12;y=widget.winfo_rooty()+widget.winfo_height()+6
            win=tk.Toplevel(widget);win.overrideredirect(True);win.configure(bg=BORDER)
            tk.Label(win,text=text,bg=THEME['surface'],fg=TEXT,font=ui.font_tuple(self.fonts,'ui',9),padx=8,pady=4,justify='left',wraplength=360).pack(padx=1,pady=1)
            win.update_idletasks();win.geometry(f'+{x}+{y}');win.attributes('-topmost',True)
            state['win']=win
        def enter(event=None):
            if state['job']:widget.after_cancel(state['job'])
            state['job']=widget.after(550,show)
        def leave(event=None):
            if state['job']:
                try:widget.after_cancel(state['job'])
                except tk.TclError:pass
                state['job']=None
            if state['win'] is not None:
                try:state['win'].destroy()
                except tk.TclError:pass
                state['win']=None
        widget.bind('<Enter>',enter,add='+');widget.bind('<Leave>',leave,add='+');widget.bind('<ButtonPress-1>',leave,add='+')

    def _choose_interface(self,mode):
        if self.busy or mode not in ('basic','advanced') or mode==self.interface_mode:return False
        self.interface_mode=mode
        err=save_interface_prefs({'mode':self.interface_mode,'view':self.view_mode,'sort':self.sort_mode})
        self._rebuild_ui()
        if err:messagebox.showwarning(tr('interface_label'),str(err))
        self._set_status(tr('interface_switched',mode=tr('interface_'+mode)))
        return True

    def _on_search_change(self,*args):
        self.search_text=self.search_var.get()
        if self._search_job:
            try:self.after_cancel(self._search_job)
            except tk.TclError:pass
        self._search_job=self.after(160,self._apply_search_refresh)

    def _apply_search_refresh(self):
        self._search_job=None
        self.refresh()

    def _clear_search_event(self,event=None):
        self.clear_search()
        return 'break'

    def clear_search(self):
        if getattr(self,'search_var',None) is not None:self.search_var.set('')
        self.search_text=''
        self.refresh()

    def clear_search_and_filters(self):
        if getattr(self,'search_var',None) is not None:self.search_var.set('')
        self.search_text=''
        self.active_filter='all'
        self.sort_mode='manual'
        if getattr(self,'filter_var',None) is not None and getattr(self,'_filter_labels',None):
            self.filter_var.set(self._filter_labels[0])
        if getattr(self,'sort_var',None) is not None and getattr(self,'_sort_labels',None):
            self.sort_var.set(self._sort_labels[0])
        save_interface_prefs({'mode':self.interface_mode,'view':self.view_mode,'sort':self.sort_mode})
        self.refresh()

    def _on_filter_selected(self,event=None):
        label=self.filter_var.get() if self.filter_var is not None else ''
        self.active_filter=self._filter_codes[self._filter_labels.index(label)] if label in self._filter_labels else 'all'
        self.refresh()

    def _on_sort_selected(self,event=None):
        label=self.sort_var.get() if self.sort_var is not None else ''
        self.sort_mode=self._sort_codes[self._sort_labels.index(label)] if label in self._sort_labels else 'manual'
        save_interface_prefs({'mode':self.interface_mode,'view':self.view_mode,'sort':self.sort_mode})
        self.refresh()

    def _choose_view(self,mode):
        if mode not in ('cards','compact') or mode==self.view_mode:return False
        self.view_mode=mode
        toggle=getattr(self,'view_toggle',None)
        if toggle is not None:
            try:toggle._value=mode;toggle._redraw()
            except tk.TclError:pass
        save_interface_prefs({'mode':self.interface_mode,'view':self.view_mode,'sort':self.sort_mode})
        self.refresh()
        return True

    def focus_search(self):
        entry=getattr(self,'search_entry',None)
        if entry is not None and entry.winfo_exists():
            entry.focus_set();entry.select_range(0,'end')

    def _choose_language(self,lang):
        if self.busy:return False
        global CURRENT_LANG
        if lang not in ('pt','en') or lang==CURRENT_LANG:return False
        CURRENT_LANG=lang
        err=_save_language(lang)
        self._rebuild_ui()
        if err:messagebox.showwarning(tr('lang_saved_error_title'),tr('lang_saved_error',exc=str(err)))
        return True

    def _choose_theme(self,name):
        if self.busy or name not in ui.PALETTES or name==THEME_NAME:return False
        select_theme(name)
        err=save_theme(name)
        self.configure(bg=BG)
        self.setup_styles()
        self._rebuild_ui()
        if err:messagebox.showwarning(tr('theme_saved_error_title'),tr('theme_saved_error',exc=str(err)))
        return True

    def _root_caption(self):
        return tr('root_label')+'   ·   '+str(self.base)+'   ·   '+tr('catalog_label')+': '+self.catalog_path.name

    def _rebuild_ui(self):
        self.busy=False
        job=getattr(self,'_tutorial_lock_job',None)
        if job:
            try:self.after_cancel(job)
            except tk.TclError:pass
        self._tutorial_lock_job=None
        self._tutorial_geometry=None
        for attr in ('_tour_track_job','_tour_lock_after'):
            job=getattr(self,attr,None)
            if job:
                try:self.after_cancel(job)
                except tk.TclError:pass
            setattr(self,attr,None)
        self._tour_geometry=None
        self._tour_highlight_signature=None
        self._release_main_lock()
        for w in self.winfo_children():
            w.destroy()
        self._tour_highlights=[]
        self._tour_window=None
        self._tutorial_window=None
        self._vault_dialog=None
        self.controls=[];self.checks=[];self.images={}
        self._toolbar_signature=None
        self._status_action=None
        self.configure(bg=BG)
        self.title(tr('app_title')+' — v'+VERSION)
        self._style_titlebar()
        fonts=self.fonts;tokens=THEME

        # Cabeçalho: marca, título + versão e seletores de idioma/tema.
        header=tk.Frame(self,bg=BG)
        self._header=header
        header.pack(fill='x',padx=32,pady=(22,14))
        self._init_preferences(header)
        ui.create_brand_mark(header,tokens,size=46,bg=BG).pack(side='left',padx=(0,14))
        titles=tk.Frame(header,bg=BG)
        titles.pack(side='left',fill='x',expand=True)
        title_row=tk.Frame(titles,bg=BG)
        title_row.pack(anchor='w')
        tk.Label(
            title_row,text=tr('header_title'),font=ui.font_tuple(fonts,'display',23,'bold'),
            fg=TEXT,bg=BG,
        ).pack(side='left')
        tk.Label(
            title_row,text='v'+VERSION,font=ui.font_tuple(fonts,'ui',9,'bold'),
            fg=tokens['on_accent_soft'],bg=tokens['accent_soft'],padx=9,pady=3,
        ).pack(side='left',padx=(12,0),pady=(4,0))
        tk.Label(
            titles,text=tr('header_subtitle'),font=ui.font_tuple(fonts,'ui',10),
            fg=MUTED,bg=BG,
        ).pack(anchor='w',pady=(4,0))
        tk.Frame(self,bg=BORDER,height=1).pack(fill='x',padx=32,pady=(0,14))

        # Barra de ações.
        tools=tk.Frame(self,bg=BG)
        tools.pack(fill='x',padx=32,pady=(0,8))
        self._toolbar=tools
        self._toolbar_actions={}
        actions=[
            ('add',tr('btn_add'),self.add,'soft'),
            ('configure',tr('btn_configure'),self.edit,'secondary'),
        ]
        if self.interface_mode=='advanced':
            actions += [
                ('item_folder',tr('btn_open_item_folder'),self.open_destination,'secondary'),
                ('root_folder',tr('btn_open_root_folder'),self.open_root,'secondary'),
                ('simulate',tr('btn_simulate'),self.simulate_selected,'secondary'),
                ('history',tr('btn_history'),self.open_history,'secondary'),
                ('backups',tr('btn_backups'),self.open_backups_center,'secondary'),
            ]
        actions.append(('more',tr('btn_more_options'),self.more_menu,'secondary'))
        tooltips={'add':'tooltip_add','configure':'tooltip_configure','item_folder':'tooltip_item_folder','root_folder':'tooltip_root_folder','simulate':'tooltip_simulate','history':'tooltip_history','backups':'tooltip_backups','more':'tooltip_more'}
        self.more_options_btn=None
        for key,text,cmd,kind in actions:
            b=self.button(tools,text,cmd,kind=kind)
            b.pack(side='left',padx=(0,8))
            self._attach_tooltip(b,tr(tooltips[key]))
            self._toolbar_actions[key]=b
            if key=='more':self.more_options_btn=b
            else:self.controls.append(b)

        # Busca (sempre) e filtros/ordenação/visão (interface avançada).
        search_row=tk.Frame(self,bg=BG)
        search_row.pack(fill='x',padx=32,pady=(0,8))
        tk.Label(search_row,text=tr('search_label'),bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',9)).pack(side='left',padx=(0,6))
        self.search_var=tk.StringVar(value=self.search_text)
        self.search_entry=ttk.Entry(search_row,textvariable=self.search_var,width=20)
        self.search_entry.pack(side='left',fill='x',expand=True)
        self.search_entry.bind('<Escape>',self._clear_search_event)
        self.search_clear_btn=self.button(search_row,'×',self.clear_search,kind='ghost',height=30)
        self.search_clear_btn.pack(side='left',padx=(4,0))
        self._attach_tooltip(self.search_entry,tr('tooltip_search'))
        self._attach_tooltip(self.search_clear_btn,tr('tooltip_clear_search'))
        self.search_var.trace_add('write',self._on_search_change)
        self.filter_var=None;self.filter_combo=None;self.sort_var=None;self.sort_combo=None;self.view_toggle=None
        if self.interface_mode=='advanced':
            tk.Label(search_row,text=tr('filter_label'),bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',9)).pack(side='left',padx=(12,6))
            self._filter_codes=['all','ready','error','selected','exe_msi','archives']
            self._filter_labels=[tr('filter_all'),tr('filter_ready'),tr('filter_error'),tr('filter_selected'),tr('filter_exe_msi'),tr('filter_archives')]
            self.filter_var=tk.StringVar(value=self._filter_labels[self._filter_codes.index(self.active_filter) if self.active_filter in self._filter_codes else 0])
            self.filter_combo=ttk.Combobox(search_row,textvariable=self.filter_var,values=self._filter_labels,state='readonly',width=13)
            self.filter_combo.pack(side='left')
            self.filter_combo.bind('<<ComboboxSelected>>',self._on_filter_selected)
            self._attach_tooltip(self.filter_combo,tr('tooltip_filter'))
            tk.Label(search_row,text=tr('sort_label'),bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',9)).pack(side='left',padx=(10,6))
            self._sort_codes=['manual','name','status','type']
            self._sort_labels=[tr('sort_manual'),tr('sort_name'),tr('sort_status'),tr('sort_type')]
            self.sort_var=tk.StringVar(value=self._sort_labels[self._sort_codes.index(self.sort_mode) if self.sort_mode in self._sort_codes else 0])
            self.sort_combo=ttk.Combobox(search_row,textvariable=self.sort_var,values=self._sort_labels,state='readonly',width=17)
            self.sort_combo.pack(side='left')
            self.sort_combo.bind('<<ComboboxSelected>>',self._on_sort_selected)
            self._attach_tooltip(self.sort_combo,tr('tooltip_sort'))
            tk.Label(search_row,text=tr('view_label'),bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',9)).pack(side='left',padx=(10,6))
            self.view_toggle=ui.SegmentedToggle(
                search_row,[('cards',tr('view_cards')),('compact',tr('view_compact'))],
                self.view_mode,self._choose_view,tokens=tokens,font=ui.font_tuple(fonts,'ui',9),bg=BG,
            )
            self.view_toggle.pack(side='left')
            self._attach_tooltip(self.view_toggle,tr('tooltip_view'))
        self.root_text=tk.StringVar(value=self._root_caption())
        self.root_label=None
        if self.interface_mode=='advanced':
            self.root_label=tk.Label(
                self,textvariable=self.root_text,anchor='w',fg=MUTED,bg=BG,
                font=ui.font_tuple(fonts,'ui',9),
            )
            self.root_label.pack(fill='x',padx=34,pady=(0,10))

        # Catálogo com rolagem.
        area=tk.Frame(self,bg=BORDER,bd=1)
        self._catalog_area=area
        area.pack(fill='both',expand=True,padx=32)
        self.canvas=tk.Canvas(area,bg=PANEL,highlightthickness=0,height=280)
        sb=ttk.Scrollbar(area,orient='vertical',command=self.canvas.yview)
        self._catalog_scroll=sb
        self.canvas.configure(yscrollcommand=sb.set)
        self.canvas.pack(side='left',fill='both',expand=True)
        self.cards=tk.Frame(self.canvas,bg=PANEL)
        self.window=self.canvas.create_window((0,0),window=self.cards,anchor='nw')
        self.cards.bind('<Configure>',self._on_cards_configure)
        self.canvas.bind('<Configure>',self._on_canvas_configure)
        self.bind('<MouseWheel>',self.mousewheel)

        # Seleção e ação principal.
        selection=tk.Frame(self,bg=BG)
        selection.pack(fill='x',padx=32,pady=(12,10))
        self.allvar=tk.BooleanVar(value=False)
        self.allcheck=ui.RoundCheck(
            selection,self.allvar,self.mark_all,tokens=tokens,
            font=ui.font_tuple(fonts,'ui',10),text=tr('btn_select_all'),bg=BG,size=20,
        )
        self.allcheck.pack(side='left')
        self.select_filtered_btn=None
        if self.interface_mode=='advanced':
            self.select_filtered_btn=self.button(selection,tr('btn_select_filtered'),self.select_filtered,kind='secondary',height=30)
            self.select_filtered_btn.pack(side='left',padx=(16,0))
            self.controls.append(self.select_filtered_btn)
        self.count=tk.StringVar()
        tk.Label(
            selection,textvariable=self.count,bg=BG,fg=MUTED,
            font=ui.font_tuple(fonts,'ui',9),
        ).pack(side='right')
        self.run=self.button(self,tr('btn_install'),self.start,primary=True)
        self.run.pack(fill='x',padx=32)

        # Progresso da fila.
        progressrow=tk.Frame(self,bg=BG)
        progressrow.pack(fill='x',padx=32,pady=(12,8))
        self.progress=ttk.Progressbar(progressrow)
        self.progress.pack(side='left',fill='x',expand=True,padx=(0,12),pady=5)
        self.progress_count=tk.StringVar(value='')
        tk.Label(
            progressrow,textvariable=self.progress_count,bg=BG,fg=MUTED,
            font=ui.font_tuple(fonts,'ui',9,'bold'),
        ).pack(side='left',padx=(0,12))
        self.cancel=self.button(progressrow,tr('btn_stop'),self.stop.set,height=34)
        self.cancel.configure(state='disabled')
        self.cancel.pack(side='right')

        # Registro de instalação (card escuro nas duas paletas).
        loghead=tk.Frame(self,bg=BG)
        loghead.pack(fill='x',padx=32,pady=(6,6))
        tk.Label(
            loghead,text=tr('log_title'),bg=BG,fg=TEXT,
            font=ui.font_tuple(fonts,'ui',10,'bold'),
        ).pack(side='left')
        self.log_open_btn=self.button(loghead,tr('btn_open_logs'),self.open_logs_folder,height=32)
        self.log_open_btn.pack(side='right')
        self.log_view_btn=self.button(loghead,tr('btn_view_log'),self.open_log_viewer,height=32)
        self.log_view_btn.pack(side='right',padx=(0,8))
        logframe=tk.Frame(self,bg=tokens['log_bg'],highlightthickness=1,highlightbackground=BORDER,bd=0)
        logframe.pack(fill='x',padx=32)
        self.log=tk.Text(
            logframe,height=4,bg=tokens['log_bg'],fg=tokens['log_fg'],
            font=ui.font_tuple(fonts,'mono',9),wrap='word',state='disabled',relief='flat',
            bd=0,padx=14,pady=10,insertbackground=tokens['log_fg'],
            selectbackground=tokens['log_select'],selectforeground=tokens['log_fg'],
            highlightthickness=0,
        )
        logs=ttk.Scrollbar(logframe,command=self.log.yview,style='Log.Vertical.TScrollbar')
        self._log_scroll=logs
        def sync_log_scroll(first,last):
            logs.set(first,last)
            needed=not(float(first)<=0.0 and float(last)>=1.0)
            if needed and not logs.winfo_manager():logs.pack(side='right',fill='y',before=self.log)
            elif not needed and logs.winfo_manager():logs.pack_forget()
        self.log.pack(side='left',fill='both',expand=True)
        self.log.configure(yscrollcommand=sync_log_scroll)
        if not self._log_lines:
            self._log_lines.append(tr('log_welcome',version=VERSION)+'\n')
        self.log.configure(state='normal')
        self.log.insert('end',''.join(self._log_lines))
        self.log.see('end')
        self.log.configure(state='disabled')
        self.log.update_idletasks()
        sync_log_scroll(*self.log.yview())

        statusbar=tk.Frame(self,bg=BG)
        self._statusbar=statusbar
        statusbar.columnconfigure(0,weight=1)
        self.info=tk.StringVar(value=tr('status_ready'))
        tk.Label(
            statusbar,textvariable=self.info,bg=BG,fg=MUTED,anchor='w',
            font=ui.font_tuple(fonts,'ui',9),
        ).grid(row=0,column=0,sticky='w')
        self.status_action_btn=self.button(statusbar,tr('btn_open_folder'),self._invoke_status_action,kind='soft',height=30)
        self.status_action_btn.grid(row=0,column=1,padx=(12,0),sticky='e')
        self.status_action_btn.grid_remove()
        self.undo_btn=self.button(statusbar,tr('btn_undo_remove'),self.undo_remove,kind='soft',height=30)
        self.undo_btn.grid(row=0,column=2,padx=(8,0),sticky='e')
        self.undo_btn.grid_remove()
        self._refresh_status_buttons()
        statusbar.pack(fill='x',padx=32,pady=(8,14))
        self._reserve_footer(area,selection,progressrow,loghead,logframe)
        self.after(180,self._layout_toolbar)
        self.refresh()

    def _monitor_scale_percent(self):
        try:
            import ctypes
            from ctypes import wintypes
            user32=ctypes.WinDLL('user32',use_last_error=True)
            user32.MonitorFromWindow.argtypes=[wintypes.HWND,wintypes.DWORD]
            user32.MonitorFromWindow.restype=wintypes.HANDLE
            monitor=user32.MonitorFromWindow(self.winfo_id(),2)
            api=ctypes.WinDLL('shcore',use_last_error=True).GetScaleFactorForMonitor
            api.argtypes=[wintypes.HANDLE,ctypes.POINTER(ctypes.c_int)]
            api.restype=ctypes.c_long
            value=ctypes.c_int(100)
            if api(monitor,ctypes.byref(value))==0 and 100<=value.value<=500:return value.value
        except (OSError,AttributeError):pass
        return None
    def _setup_scale_limit(self):
        self._scale_detected=self._monitor_scale_percent()
        self._scale_seen=self._scale_detected
        self._scale_stable=0
        self._scale_pending=False
        self._scale_notice=False
        actual=self._scale_detected or 100
        self._ui_ratio=min(1.0,250.0/actual)
        natural=float(self.tk.call('tk','scaling'))
        if self._ui_ratio<1.0:self.tk.call('tk','scaling',natural*self._ui_ratio)
    def _px(self,value):
        return max(1,round(value*getattr(self,'_ui_ratio',1.0)))
    def _scale_widget_spacing(self,parent):
        ratio=self._ui_ratio
        if ratio>=0.999:return
        def padding_values(widget,raw):
            if isinstance(raw,(int,float)):
                return (raw,)
            if isinstance(raw,(tuple,list)):
                return tuple(raw)
            if isinstance(raw,(str,bytes,bytearray)):
                return tuple(widget.tk.splitlist(raw))
            return tuple(widget.tk.splitlist(str(raw)))
        for widget in parent.winfo_children():
            if isinstance(widget,tk.Toplevel):continue
            if not getattr(widget,'_spacing_capped',False):
                try:
                    options=widget.keys()
                    for key in ('padx','pady','borderwidth','highlightthickness'):
                        if key in options:
                            try:
                                value=widget.winfo_pixels(widget.cget(key))
                                widget.configure(**{key:max(0,round(value*ratio))})
                            except (ValueError,TypeError,tk.TclError):pass
                    manager=widget.winfo_manager()
                    if manager in ('pack','grid'):
                        data=widget.pack_info() if manager=='pack' else widget.grid_info()
                        changes={}
                        for key in ('padx','pady','ipadx','ipady'):
                            if key not in data:continue
                            try:
                                values=padding_values(widget,data[key])
                                if not values:continue
                                changed=tuple(max(0,round(widget.winfo_pixels(v)*ratio)) for v in values)
                                changes[key]=changed if len(changed)>1 else changed[0]
                            except (ValueError,TypeError,tk.TclError):continue
                        if changes:
                            if manager=='pack':widget.pack_configure(**changes)
                            else:widget.grid_configure(**changes)
                    widget._spacing_capped=True
                except (ValueError,TypeError,tk.TclError):pass
            self._scale_widget_spacing(widget)
    def _reserve_footer(self,area,selection,progressrow,loghead,logframe):
        statusbar=getattr(self,'_statusbar',None)
        if statusbar is None:return
        for widget in (area,selection,self.run,progressrow,loghead,logframe,statusbar):widget.pack_forget()
        statusbar.pack(side='bottom',fill='x',padx=32,pady=(6,12))
        if self.interface_mode=='advanced':
            logframe.pack(side='bottom',fill='x',padx=32)
            loghead.pack(side='bottom',fill='x',padx=32,pady=(4,6))
        progressrow.pack(side='bottom',fill='x',padx=32,pady=(8,6))
        self.run.pack(side='bottom',fill='x',padx=32)
        selection.pack(side='bottom',fill='x',padx=32,pady=8)
        area.pack(side='top',fill='both',expand=True,padx=32)
        self.log.configure(height=4)
        self._scale_widget_spacing(self)
    def _watch_scale_changes(self):
        current=self._monitor_scale_percent()
        if current is not None and self._scale_detected is not None:
            if current==self._scale_seen:self._scale_stable+=1
            else:self._scale_seen=current;self._scale_stable=0
            changed=current!=self._scale_detected and self._scale_stable>=2
            if current==self._scale_detected:
                self._scale_pending=False;self._scale_notice=False
            if changed:
                self._scale_pending=True
                editing=any(isinstance(w,tk.Toplevel) and w.winfo_exists() for w in self.winfo_children())
                if self.busy or editing:
                    if not self._scale_notice:
                        self.emit(tr('log_scale_changed'))
                        self._scale_notice=True
                else:
                    self._restart_after_scale()
                    return
        self.after(1500,self._watch_scale_changes)
    def _restart_after_scale(self):
        try:
            self.save()
            if getattr(sys,'frozen',False):command=[sys.executable,'--scale-restart']
            else:command=[sys.executable,str(Path(__file__).resolve()),'--scale-restart']
            restart_env=os.environ.copy()
            if getattr(sys,'frozen',False):restart_env['PYINSTALLER_RESET_ENVIRONMENT']='1'
            spawn_process(command,cwd=str(Path(sys.executable).parent) if getattr(sys,'frozen',False) else str(Path(__file__).resolve().parent),env=restart_env)
        except (OSError,ValueError) as exc:
            self.emit(tr('log_restart_fail',exc=str(exc)))
            self._scale_detected=self._scale_seen
            self.after(1500,self._watch_scale_changes)
            return
        self.destroy()
    def setup_styles(self):
        """Estilos ttk derivados da paleta fixa ativa (entradas, listas, rolagem)."""
        t=THEME;f=self.fonts;s=ttk.Style(self);s.theme_use('clam')
        s.configure('.',background=BG,foreground=TEXT,font=ui.font_tuple(f,'ui',10),fieldbackground=t['entry_bg'],bordercolor=t['border'],lightcolor=t['border'],darkcolor=t['border'],troughcolor=t['panel'])
        s.configure('TFrame',background=BG)
        s.configure('TLabel',background=BG,foreground=TEXT,font=ui.font_tuple(f,'ui',10))
        s.configure('TButton',background=t['surface'],foreground=TEXT,font=ui.font_tuple(f,'ui',10,'bold'),padding=8)
        s.map('TButton',background=[('active',t['hover']),('pressed',t['surface_alt'])],foreground=[('active',TEXT),('disabled',t['faint'])])
        s.configure('TEntry',fieldbackground=t['entry_bg'],foreground=t['entry_fg'],insertcolor=t['entry_fg'],bordercolor=t['border'],lightcolor=t['border'],darkcolor=t['border'],padding=6)
        s.map('TEntry',fieldbackground=[('disabled',t['entry_disabled_bg']),('readonly',t['surface_alt'])],foreground=[('disabled',t['faint'])])
        s.configure('TCombobox',fieldbackground=t['entry_bg'],foreground=t['entry_fg'],arrowcolor=t['muted'],background=t['surface'],bordercolor=t['border'],lightcolor=t['border'],darkcolor=t['border'],padding=6)
        s.map('TCombobox',fieldbackground=[('readonly',t['entry_bg']),('disabled',t['entry_disabled_bg'])],foreground=[('readonly',t['entry_fg']),('disabled',t['faint'])],selectforeground=[('readonly',t['entry_fg'])],selectbackground=[('readonly',t['list_select_bg'])],background=[('active',t['surface_alt']),('pressed',t['surface_alt'])],arrowcolor=[('active',t['text'])])
        self.option_add('*TCombobox*Listbox.background',t['entry_bg'])
        self.option_add('*TCombobox*Listbox.foreground',t['entry_fg'])
        self.option_add('*TCombobox*Listbox.selectBackground',t['list_select_bg'])
        self.option_add('*TCombobox*Listbox.selectForeground',t['list_select_fg'])
        s.configure('TCheckbutton',background=BG,foreground=TEXT,font=ui.font_tuple(f,'ui',10),indicatorcolor=t['entry_bg'])
        s.map('TCheckbutton',background=[('active',BG)],foreground=[('active',TEXT),('disabled',t['faint'])],indicatorcolor=[('selected',t['accent']),('active',t['accent']),('disabled',t['border_strong'])])
        s.configure('Horizontal.TProgressbar',background=t['accent'],troughcolor=t['surface_alt'],bordercolor=t['border'],lightcolor=t['accent'],darkcolor=t['accent'],thickness=8,borderwidth=0)
        s.configure('Treeview',background=t['surface'],fieldbackground=t['surface'],foreground=TEXT,bordercolor=t['border'],lightcolor=t['border'],darkcolor=t['border'],rowheight=self._px(30),font=ui.font_tuple(f,'ui',9),borderwidth=0)
        s.map('Treeview',background=[('selected',t['accent_soft'])],foreground=[('selected',t['on_accent_soft'])])
        s.configure('Treeview.Heading',background=t['surface_alt'],foreground=t['text'],bordercolor=t['border'],lightcolor=t['border'],darkcolor=t['border'],relief='flat',font=ui.font_tuple(f,'ui',9,'bold'),padding=(8,6))
        s.map('Treeview.Heading',background=[('active',t['hover'])])
        s.configure('Vertical.TScrollbar',background=t['scrollbar_thumb'],troughcolor=t['scrollbar_bg'],bordercolor=t['scrollbar_bg'],darkcolor=t['scrollbar_thumb'],lightcolor=t['scrollbar_thumb'],arrowcolor=t['muted'],gripcount=0)
        s.map('Vertical.TScrollbar',background=[('active',t['scrollbar_hover']),('pressed',t['scrollbar_hover'])],arrowcolor=[('active',t['text'])])
        s.configure('Log.Vertical.TScrollbar',background=t['scrollbar_thumb'],troughcolor=t['log_bg'],bordercolor=t['log_bg'],darkcolor=t['scrollbar_thumb'],lightcolor=t['scrollbar_thumb'],arrowcolor=t['log_muted'],gripcount=0)
        s.map('Log.Vertical.TScrollbar',background=[('active',t['scrollbar_hover']),('pressed',t['scrollbar_hover'])],arrowcolor=[('active',t['log_fg'])])
        slim=[('Vertical.Scrollbar.trough',{'sticky':'ns','children':[('Vertical.Scrollbar.thumb',{'sticky':'nswe'})]})]
        s.layout('Vertical.TScrollbar',slim)
        s.layout('Log.Vertical.TScrollbar',slim)
    def button(self,parent,text,cmd,primary=False,kind=None,height=None):
        """Cria um botão arredondado coerente com o tema atual."""
        if kind is None:kind='primary' if primary else 'secondary'
        if height is None:height=46 if kind=='primary' else 36
        font_size=12 if kind=='primary' else 10
        return ui.PillButton(
            parent,text,cmd,tokens=THEME,font=ui.font_tuple(self.fonts,'ui',font_size,'bold'),
            kind=kind,height=height,padding=22 if kind=='primary' else 16,
        )
    def load_catalog(self):
        default_catalog=self.catalog_path==CONFIG
        if default_catalog and not CONFIG.exists() and (OLD_ROOT/'catalogo.json').exists():
            if messagebox.askyesno(tr('msg_catalog_copy_title'),tr('msg_catalog_copy_question')):
                try:
                    shutil.copy2(OLD_ROOT/'catalogo.json',self.catalog_path)
                    if (OLD_ROOT/'preferencias.json').exists():shutil.copy2(OLD_ROOT/'preferencias.json',SETTINGS)
                    self.base=configured_root();self.root_text.set(self._root_caption())
                except OSError as exc:messagebox.showerror('Importação',str(exc))
        try:
            if self.catalog_path.exists():
                data=json.loads(self.catalog_path.read_text(encoding='utf-8'))
                if not isinstance(data,list) or not all(isinstance(i,dict) and all(k in i for k in ('name','source','action')) for i in data):raise ValueError('Catálogo inválido.')
                cripto.normalize_items(data)
                self.items=data
        except Exception as exc:
            if self.catalog_path.exists():shutil.copy2(self.catalog_path,self.catalog_path.with_name(self.catalog_path.stem+'.invalido-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S')+'.json'))
            self.items=[];messagebox.showerror(tr('msg_catalog_error_title'),tr('msg_catalog_invalid',exc=str(exc)))
    def save(self):
        self.catalog_path.parent.mkdir(parents=True,exist_ok=True)
        try:
            write_json(self.catalog_path,self._items_for_storage())
            return True
        except cripto.VaultCancelled as exc:
            self._set_status(str(exc) or tr('vault_cancelled_status'));return False
        except cripto.VaultError as exc:
            messagebox.showerror(tr('vault_title'),tr('vault_generic_error',exc=str(exc)));return False

    # ---------- cofre de senhas AES-256-GCM + Argon2id ----------
    def _has_plain_passwords(self,items=None):
        for item in (self.items if items is None else items):
            if isinstance(item,dict):
                value=item.get('password','')
                if isinstance(value,str) and value and not cripto.is_encrypted(value):return True
        return False

    def _has_locked_passwords(self,items=None):
        for item in (self.items if items is None else items):
            if isinstance(item,dict) and item.get('password_enc'):return True
        return False

    def _vault_password_dialog(self,create=False):
        if self._vault_dialog is not None and self._vault_dialog.winfo_exists():return None
        w=tk.Toplevel(self);w.title(tr('vault_title'));w.configure(bg=BG);w.resizable(False,False);w.transient(self);w.grab_set();self._style_dialog(w)
        self._vault_dialog=w
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=24,pady=(20,0))
        tk.Label(wrap,text=tr('vault_title'),bg=BG,fg=TEXT,font=ui.font_tuple(self.fonts,'display',18,'bold')).pack(anchor='w')
        tk.Label(wrap,text=tr('vault_create_intro' if create else 'vault_unlock_intro'),bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',10),justify='left',anchor='w',wraplength=540).pack(anchor='w',pady=(6,14))
        form=tk.Frame(wrap,bg=BG);form.pack(fill='x');form.columnconfigure(1,weight=1)
        pw_var=tk.StringVar();confirm_var=tk.StringVar()
        tk.Label(form,text=tr('vault_master_password'),bg=BG,fg=TEXT,font=ui.font_tuple(self.fonts,'ui',10)).grid(row=0,column=0,sticky='w',padx=(0,12),pady=6)
        pw_entry=ttk.Entry(form,textvariable=pw_var,show='*',width=36);pw_entry.grid(row=0,column=1,sticky='ew',pady=6)
        if create:
            tk.Label(form,text=tr('vault_confirm_password'),bg=BG,fg=TEXT,font=ui.font_tuple(self.fonts,'ui',10)).grid(row=1,column=0,sticky='w',padx=(0,12),pady=6)
            confirm_entry=ttk.Entry(form,textvariable=confirm_var,show='*',width=36);confirm_entry.grid(row=1,column=1,sticky='ew',pady=6)
        else:confirm_entry=None
        show_var=tk.BooleanVar(value=False)
        def toggle_show():
            char='' if show_var.get() else '*';pw_entry.configure(show=char)
            if confirm_entry is not None:confirm_entry.configure(show=char)
        ui.RoundCheck(form,show_var,command=toggle_show,tokens=THEME,font=ui.font_tuple(self.fonts,'ui',10),text=tr('vault_show_password'),bg=BG,size=18).grid(row=2,column=0,columnspan=2,sticky='w',pady=(6,2))
        feedback=tk.StringVar(value='')
        tk.Label(wrap,textvariable=feedback,bg=BG,fg=THEME['error'],font=ui.font_tuple(self.fonts,'ui',9),justify='left',anchor='w',wraplength=540).pack(fill='x',pady=(8,0))
        result={'password':None}
        def submit(event=None):
            value=pw_var.get()
            if not value:
                feedback.set(tr('vault_required'));pw_entry.focus_set();return 'break'
            if create:
                if len(value)<cripto.MIN_MASTER_LENGTH:
                    feedback.set(tr('vault_min_length'));pw_entry.focus_set();return 'break'
                if value!=confirm_var.get():
                    feedback.set(tr('vault_mismatch'));confirm_entry.focus_set();return 'break'
            result['password']=value;w.destroy();return 'break'
        def cancel():
            result['password']=None;w.destroy()
        w.protocol('WM_DELETE_WINDOW',cancel);w.bind('<Escape>',lambda e:cancel());w.bind('<Return>',submit)
        footer=tk.Frame(w,bg=BG);footer.pack(fill='x',padx=24,pady=(12,18))
        self.button(footer,tr('btn_cancel'),cancel).pack(side='left')
        self.button(footer,tr('vault_btn_create' if create else 'vault_btn_unlock'),submit,primary=True,height=38).pack(side='right')
        self._center_dialog(w,min_width=600)
        pw_entry.focus_set()
        try:
            self.wait_window(w)
        finally:
            try:
                if self._vault_dialog is w:self._vault_dialog=None
            except tk.TclError:pass
        return result['password']

    def _encrypt_existing_backups(self):
        if not self._vault_key:return 0
        count=0
        candidates=[]
        for folder,pattern in ((ROOT,'*.json'),(ROOT,'*.bak'),(BACKUPS,'*.json')):
            try:candidates.extend(p for p in folder.glob(pattern) if p.is_file())
            except OSError:pass
        seen=set()
        for path in candidates:
            try:key=str(path.resolve())
            except OSError:key=str(path)
            if key in seen or path==VAULT_FILE:continue
            seen.add(key)
            try:
                if cripto.encrypt_backup_file(path,self._vault_key):count+=1
            except Exception:pass
        return count

    def _ensure_vault_unlocked(self):
        if self._vault_key:
            if self._has_locked_passwords():
                try:cripto.decrypt_items(self.items,self._vault_key)
                except cripto.VaultError:
                    messagebox.showerror(tr('vault_title'),tr('vault_corrupt_or_wrong'),parent=self);return False
            return True
        if cripto.vault_exists(VAULT_FILE):
            while True:
                password=self._vault_password_dialog(create=False)
                if password is None:
                    self._set_status(tr('vault_cancelled_status'));return False
                try:
                    key=cripto.unlock_vault(VAULT_FILE,password);break
                except cripto.InvalidMasterPassword:
                    messagebox.showwarning(tr('vault_title'),tr('vault_wrong_password'),parent=self);continue
                except cripto.VaultError as exc:
                    messagebox.showerror(tr('vault_title'),tr('vault_generic_error',exc=str(exc)),parent=self);return False
            try:cripto.decrypt_items(self.items,key)
            except cripto.VaultError:
                messagebox.showerror(tr('vault_title'),tr('vault_corrupt_or_wrong'),parent=self);return False
            self._vault_key=key
            self._persist_vault_catalog()
            migrated=self._encrypt_existing_backups()
            self._set_status(tr('vault_unlocked_status'))
            if migrated:self._set_status(tr('vault_unlocked_status')+' '+tr('vault_backup_migrated'))
            return True
        if self._has_locked_passwords():
            messagebox.showerror(tr('vault_title'),tr('vault_no_vault_for_tokens'),parent=self);return False
        while True:
            password=self._vault_password_dialog(create=True)
            if password is None:
                self._set_status(tr('vault_cancelled_status'));return False
            try:
                key=cripto.create_vault(VAULT_FILE,password);break
            except cripto.VaultError as exc:
                messagebox.showerror(tr('vault_title'),tr('vault_generic_error',exc=str(exc)),parent=self);return False
            except OSError as exc:
                messagebox.showerror(tr('vault_title'),tr('vault_generic_error',exc=str(exc)),parent=self);return False
        self._vault_key=key
        self._persist_vault_catalog()
        migrated=self._encrypt_existing_backups()
        self._set_status(tr('vault_created_status')+(' '+tr('vault_backup_migrated') if migrated else ''))
        return True

    def _persist_vault_catalog(self):
        if not self._vault_key or not (self.catalog_path.exists() or self.items):return
        try:
            self.catalog_path.parent.mkdir(parents=True,exist_ok=True)
            write_json(self.catalog_path,cripto.tokenize_items(self.items,self._vault_key))
        except (OSError,TypeError,ValueError,cripto.VaultError):
            pass

    def _vault_startup_check(self):
        try:
            if not self.winfo_exists():return
        except tk.TclError:return
        if self._vault_key or self._vault_dialog is not None:return
        if getattr(self,'_tutorial_window',None) or getattr(self,'_tour_window',None):
            self.after(800,self._vault_startup_check);return
        if not (self._has_plain_passwords() or self._has_locked_passwords()):return
        if not self._ensure_vault_unlocked():self._set_status(tr('vault_locked_status'))

    def _items_for_storage(self):
        if self._has_plain_passwords() and not self._vault_key:
            if not self._ensure_vault_unlocked():
                raise cripto.VaultCancelled(tr('vault_save_blocked'))
        return cripto.tokenize_items(self.items,self._vault_key)

    def _prepare_loaded_items(self,data,require_vault=True):
        try:prepared=[dict(item) for item in data if isinstance(item,dict)]
        except TypeError:return None
        has_locked,has_plain=cripto.normalize_items(prepared)
        if require_vault and (has_locked or has_plain):
            if not self._ensure_vault_unlocked():return None
        if has_locked and self._vault_key:
            try:cripto.decrypt_items(prepared,self._vault_key)
            except cripto.VaultError:
                messagebox.showerror(tr('vault_title'),tr('vault_corrupt_or_wrong'));return None
        return prepared

    # ---------- janela de tutorial fixa e travada ----------
    def _lock_main_window(self,topmost=True):
        if getattr(self,'_tutorial_lock_active',False):return
        self._main_lock_attributes={}
        attrs=(('-topmost',True),('-disabled',True)) if topmost else (('-disabled',True),)
        for attr,value in attrs:
            try:
                old=self.attributes(attr)
                self._main_lock_attributes[attr]=old
                self.attributes(attr,value)
            except tk.TclError:pass
        self._tutorial_lock_active=True

    def _release_main_lock(self):
        for attr,old in list(getattr(self,'_main_lock_attributes',{}).items()):
            try:self.attributes(attr,old)
            except tk.TclError:pass
        self._main_lock_attributes={}
        self._tutorial_lock_active=False

    def _geometry_bounds(self,geometry):
        match=re.match(r'^(\d+)x(\d+)\+(\d+)\+(\d+)$',str(geometry or ''))
        return tuple(int(match.group(i)) for i in (3,4,1,2)) if match else None

    def _force_locked_window_position(self,window,geometry):
        bounds=self._geometry_bounds(geometry)
        if bounds is None or window is None or sys.platform!='win32':return
        try:
            user32=ctypes.WinDLL('user32',use_last_error=True)
            user32.GetParent.argtypes=[ctypes.c_void_p];user32.GetParent.restype=ctypes.c_void_p
            user32.SetWindowPos.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_uint]
            user32.SetWindowPos.restype=ctypes.c_int
            hwnd=user32.GetParent(window.winfo_id()) or window.winfo_id()
            x,y,width,height=bounds
            # Mantém o tamanho calculado pelo Tk (cliente); força só a posição e o topo.
            user32.SetWindowPos(hwnd,ctypes.c_void_p(-1),x,y,0,0,0x0001|0x0010|0x0040)
        except (OSError,AttributeError,tk.TclError):
            pass

    def _start_tutorial_lock(self,window,geometry):
        self._tutorial_geometry=geometry
        self._lock_main_window()
        def enforce():
            self._tutorial_lock_job=None
            w=getattr(self,'_tutorial_window',None)
            if w is None or w is not window:
                self._release_main_lock();return
            try:
                if not w.winfo_exists():
                    self._tutorial_window=None;self._release_main_lock();return
                if self._tutorial_geometry:
                    w.geometry(self._tutorial_geometry)
                w.attributes('-topmost',True)
                w.lift()
                w.focus_force()
                self._force_locked_window_position(window,self._tutorial_geometry)
            except tk.TclError as exc:
                self._tutorial_lock_error=str(exc)
            self._tutorial_lock_job=self.after(220,enforce)
        enforce()

    def _stop_tutorial_lock(self):
        job=getattr(self,'_tutorial_lock_job',None)
        if job:
            try:self.after_cancel(job)
            except tk.TclError:pass
        self._tutorial_lock_job=None
        self._tutorial_geometry=None
        self._release_main_lock()
    def resize_cards(self,event):
        self.canvas.itemconfigure(self.window,width=event.width)
        cols=1 if (self.interface_mode=='advanced' and self.view_mode=='compact') else (2 if event.width>=740 else 1)
        if cols!=self.columns:self.columns=cols;self.refresh()
    def _on_cards_configure(self,event=None):
        self.canvas.configure(scrollregion=self.canvas.bbox('all'))
        self._sync_catalog_scrollbar()
    def _on_canvas_configure(self,event):
        self.resize_cards(event)
        self._sync_catalog_scrollbar()
    def _sync_catalog_scrollbar(self):
        sb=getattr(self,'_catalog_scroll',None)
        if sb is None or not self.canvas.winfo_exists():return
        bbox=self.canvas.bbox('all')
        content_height=(bbox[3]-bbox[1]) if bbox else 0
        needed=content_height>max(1,self.canvas.winfo_height())+1
        mapped=bool(sb.winfo_manager())
        if needed and not mapped:sb.pack(side='right',fill='y',before=self.canvas)
        elif not needed and mapped:sb.pack_forget()
    def mousewheel(self,event):
        try:
            widget=self.winfo_containing(event.x_root,event.y_root)
            while widget is not None:
                if widget==self.canvas or widget==self.cards:
                    self.canvas.yview_scroll(-int(event.delta/120),'units');break
                widget=widget.master
        except tk.TclError:pass
    def get_icon(self,item):
        if Image is None:return None
        def load(path):
            try:
                stamp=Path(path).stat().st_mtime_ns;key=(path,stamp)
                if key not in self.images:
                    with Image.open(path) as im:
                        im=ImageOps.exif_transpose(im).convert('RGBA');im.thumbnail((self._px(42),self._px(42)),Image.Resampling.LANCZOS)
                        self.images[key]=ImageTk.PhotoImage(im,master=self)
                return self.images[key]
            except (OSError,ValueError):return None
        custom=str(item.get('icon') or '').strip()
        if custom:
            photo=load(custom)
            if photo is not None:return photo
        try:auto=icones.icon_path_for_item(item,ICONS)
        except Exception:auto=None
        if auto:
            return load(auto)
        return None
    def _norm_search(self,text):
        import unicodedata
        value=unicodedata.normalize('NFKD',str(text or '')).encode('ascii','ignore').decode('ascii','ignore').lower()
        return ' '.join(value.split())

    def _item_search_text(self,item):
        return self._norm_search(' '.join(str(p or '') for p in (
            item.get('name',''),item.get('description',''),item.get('source',''),
            item.get('profile_name',''),item.get('status',''),item.get('action',''),
            Path(str(item.get('source',''))).suffix,
        )))

    def _visible_indices(self):
        indices=list(range(len(self.items)))
        if self.interface_mode=='advanced':
            filt=self.active_filter
            if filt=='ready':
                indices=[i for i in indices if str(self.items[i].get('status','')) not in ERROR_STATUSES+BUSY_STATUSES]
            elif filt=='error':
                indices=[i for i in indices if str(self.items[i].get('status','')) in ERROR_STATUSES]
            elif filt=='selected':
                indices=[i for i in indices if self.items[i].get('selected')]
            elif filt=='exe_msi':
                indices=[i for i in indices if Path(str(self.items[i].get('source',''))).suffix.lower() in ('.exe','.msi')]
            elif filt=='archives':
                indices=[i for i in indices if Path(str(self.items[i].get('source',''))).suffix.lower() in ARCHIVES]
        query=self._norm_search(self.search_text)
        if query:
            tokens=query.split()
            indices=[i for i in indices if all(tok in self._item_search_text(self.items[i]) for tok in tokens)]
        if self.interface_mode=='advanced':
            if self.sort_mode=='name':
                indices.sort(key=lambda i:self._norm_search(self.items[i].get('name','')))
            elif self.sort_mode=='status':
                def rank(i):
                    status=str(self.items[i].get('status',''))
                    return 0 if status in ERROR_STATUSES else 1 if status in BUSY_STATUSES else 2
                indices.sort(key=lambda i:(rank(i),self._norm_search(self.items[i].get('name',''))))
            elif self.sort_mode=='type':
                indices.sort(key=lambda i:(Path(str(self.items[i].get('source',''))).suffix.lower(),self._norm_search(self.items[i].get('name',''))))
        return indices

    def _status_visual(self,status):
        if status in ERROR_STATUSES:return THEME['error']
        if status in BUSY_STATUSES:return THEME['warning']
        return THEME['success'] if status else THEME['muted']

    def _quick_item_alert(self,item):
        source=str(item.get('source',''))
        if not source or not Path(source).is_file():return tr('card_alert_source_missing')
        if item.get('action','')!='Instalar' and not str(item.get('dest','')).strip():return tr('card_alert_dest_missing')
        return None

    def _bind_context(self,widgets,n):
        def on_context(event,k=n):
            if self.busy:return 'break'
            self.focus_item(k)
            self.item_context_menu(k,event.x_root,event.y_root)
            return 'break'
        for w in widgets:
            if w is None:continue
            w.bind('<Button-3>',on_context,add='+')

    def refresh(self):
        top=self.canvas.yview()[0]
        for w in self.cards.winfo_children():w.destroy()
        self.checks=[];self.card_frames={};self.checkvars={}
        tokens=THEME;fonts=self.fonts
        visible=self._visible_indices()
        if self.active is not None and self.active not in visible:self.active=None
        compact=self.interface_mode=='advanced' and self.view_mode=='compact'
        if compact:self.columns=1
        else:
            width=self.canvas.winfo_width()
            self.columns=2 if width<=1 or width>=740 else 1
        if compact:
            self.cards.columnconfigure(0,weight=1,uniform='')
            self.cards.columnconfigure(1,weight=0,uniform='')
        else:
            for c in (0,1):self.cards.columnconfigure(c,weight=1 if c<self.columns else 0,uniform='cards')
        if not self.items:
            empty=tk.Frame(self.cards,bg=PANEL)
            empty.grid(row=0,column=0,columnspan=max(1,self.columns),sticky='nsew',pady=46)
            ui.create_brand_mark(empty,tokens,size=58,bg=PANEL).pack()
            tk.Label(empty,text=tr('empty_title'),bg=PANEL,fg=TEXT,font=ui.font_tuple(fonts,'display',16,'bold')).pack(pady=(16,6))
            tk.Label(empty,text=tr('empty_body'),bg=PANEL,fg=MUTED,font=ui.font_tuple(fonts,'ui',10),justify='center').pack()
            btns=tk.Frame(empty,bg=PANEL);btns.pack(pady=(16,0))
            self.button(btns,tr('btn_add'),self.add,kind='soft',height=36).pack(side='left')
            self.button(btns,tr('btn_add_folder'),self.add_folder,kind='soft',height=36).pack(side='left',padx=(8,0))
        elif not visible:
            empty=tk.Frame(self.cards,bg=PANEL)
            empty.grid(row=0,column=0,columnspan=max(1,self.columns),sticky='nsew',pady=46)
            tk.Label(empty,text=tr('empty_filter_title'),bg=PANEL,fg=TEXT,font=ui.font_tuple(fonts,'display',16,'bold')).pack(pady=(0,6))
            tk.Label(empty,text=tr('empty_filter_body'),bg=PANEL,fg=MUTED,font=ui.font_tuple(fonts,'ui',10),justify='center',wraplength=680).pack()
            self.button(empty,tr('btn_clear_filters'),self.clear_search_and_filters,kind='soft',height=36).pack(pady=(16,0))
        else:
            show_advanced=self.interface_mode=='advanced'
            for pos,n in enumerate(visible):
                item=self.items[n];active=n==self.active
                frame=tk.Frame(self.cards,bg=tokens['card'],highlightbackground=tokens['accent'] if active else tokens['border'],highlightcolor=tokens['accent'] if active else tokens['border'],highlightthickness=1,padx=12 if (compact or not show_advanced) else 16,pady=7 if compact else (12 if show_advanced else 9))
                self.card_frames[n]=frame
                var=tk.BooleanVar(value=bool(item.get('selected')))
                self.checkvars[n]=var
                ext=Path(str(item.get('source',''))).suffix.lower()
                fallback=tr('card_exe') if ext=='.exe' else tr('card_msi') if ext=='.msi' else tr('card_zip')
                status=str(item.get('status',tr('status_ready_short')))
                if compact:
                    frame.grid(row=pos,column=0,sticky='ew',padx=2,pady=3);frame.columnconfigure(2,weight=1)
                    check=ui.RoundCheck(frame,var,lambda k=n,v=var:self.toggle(k,v),tokens=tokens,font=ui.font_tuple(fonts,'ui',10),bg=tokens['card'],size=18,state='disabled' if self.busy else 'normal')
                    check.grid(row=0,column=0,padx=(0,10),sticky='w');self.checks.append(check)
                    tk.Label(frame,text=fallback,bg=tokens['accent_soft'],fg=tokens['on_accent_soft'],font=ui.font_tuple(fonts,'ui',8,'bold'),padx=8,pady=2).grid(row=0,column=1,padx=(0,10),sticky='w')
                    name=tk.Label(frame,text=item['name'],bg=tokens['card'],fg=TEXT,font=ui.font_tuple(fonts,'display',10,'bold'),anchor='w');name.grid(row=0,column=2,sticky='w')
                    state=tk.Label(frame,text='●  '+status,bg=tokens['card'],fg=self._status_visual(status),font=ui.font_tuple(fonts,'ui',9,'bold'),anchor='e');state.grid(row=0,column=3,padx=(10,8),sticky='e')
                    gear=tk.Button(frame,text='⚙',command=lambda k=n:self.edit_index(k),font=('Segoe UI Symbol',11),bg=tokens['card'],fg=tokens['muted'],activebackground=tokens['hover'],activeforeground=TEXT,disabledforeground=tokens['faint'],relief='flat',bd=0,highlightthickness=0,cursor='hand2',state='disabled' if self.busy else 'normal',width=2);gear.grid(row=0,column=4,sticky='e')
                    widgets=[frame,name,state]
                    alert=self._quick_item_alert(item)
                    if alert:
                        al=tk.Label(frame,text=alert,bg=tokens['card'],fg=tokens['warning'],font=ui.font_tuple(fonts,'ui',9),anchor='w');al.grid(row=1,column=2,columnspan=3,sticky='w',pady=(2,0));widgets.append(al)
                    for w in widgets:
                        w.bind('<Button-1>',lambda e,k=n:self.focus_item(k));w.bind('<Double-1>',lambda e,k=n:self.edit_index(k))
                    self._bind_context(widgets+[check,gear],n)
                    continue
                frame.grid(row=pos//self.columns,column=pos%self.columns,sticky='nsew',padx=12,pady=8)
                frame.columnconfigure(2,weight=1)
                icon=self.get_icon(item);icon_size=52 if show_advanced else 44
                check=ui.RoundCheck(frame,var,lambda k=n,v=var:self.toggle(k,v),tokens=tokens,font=ui.font_tuple(fonts,'ui',10),bg=tokens['card'],size=20 if show_advanced else 18,state='disabled' if self.busy else 'normal')
                rowspan=5 if show_advanced else 3
                check.grid(row=0,column=0,rowspan=rowspan,padx=(0,10),sticky='n');self.checks.append(check)
                pic=ui.IconTile(frame,tokens=tokens,text=fallback,image=icon,size=icon_size,font=ui.font_tuple(fonts,'ui',10,'bold'))
                pic.grid(row=0,column=1,rowspan=rowspan,padx=(0,14 if show_advanced else 10),sticky='w')
                wrap=320 if self.columns==2 else 620
                name=tk.Label(frame,text=item['name'],bg=tokens['card'],fg=TEXT,font=ui.font_tuple(fonts,'display',12,'bold'),anchor='w',justify='left',wraplength=wrap);name.grid(row=0,column=2,sticky='w')
                desc=None
                if show_advanced:
                    desc=tk.Label(frame,text=default_description(item),bg=tokens['card'],fg=MUTED,font=ui.font_tuple(fonts,'ui',10),anchor='w',justify='left',wraplength=wrap);desc.grid(row=1,column=2,sticky='w',pady=(4,0))
                    state=tk.Label(frame,text='●  '+status,bg=tokens['card'],fg=self._status_visual(status),font=ui.font_tuple(fonts,'ui',9,'bold'),anchor='w',justify='left',wraplength=wrap);state.grid(row=2,column=2,sticky='w',pady=(7,0))
                    next_row=3
                    profile_label=None;alert_label=None
                    profile_name=str(item.get('profile_name',''))
                    if profile_name:
                        profile_label=tk.Label(frame,text=tr('card_profile',name=profile_name),bg=tokens['card'],fg=BLUE,font=ui.font_tuple(fonts,'ui',9,'bold'),anchor='w',justify='left',wraplength=wrap);profile_label.grid(row=next_row,column=2,sticky='w',pady=(4,0));next_row+=1
                    alert=self._quick_item_alert(item)
                    if alert:
                        alert_label=tk.Label(frame,text=alert,bg=tokens['card'],fg=tokens['warning'],font=ui.font_tuple(fonts,'ui',9),anchor='w',justify='left',wraplength=wrap);alert_label.grid(row=next_row,column=2,sticky='w',pady=(4,0))
                    gear=tk.Button(frame,text='⚙',command=lambda k=n:self.edit_index(k),font=('Segoe UI Symbol',13),bg=tokens['card'],fg=tokens['muted'],activebackground=tokens['hover'],activeforeground=TEXT,disabledforeground=tokens['faint'],relief='flat',bd=0,highlightthickness=0,cursor='hand2',state='disabled' if self.busy else 'normal',width=2);gear.grid(row=0,column=3,rowspan=2,padx=(8,0),sticky='ne')
                else:
                    state=tk.Label(frame,text='●  '+status,bg=tokens['card'],fg=self._status_visual(status),font=ui.font_tuple(fonts,'ui',9,'bold'),anchor='w',justify='left',wraplength=wrap);state.grid(row=1,column=2,sticky='w',pady=(6,0))
                    profile_label=None;alert_label=None
                    alert=self._quick_item_alert(item)
                    if alert:
                        alert_label=tk.Label(frame,text=alert,bg=tokens['card'],fg=tokens['warning'],font=ui.font_tuple(fonts,'ui',9),anchor='w',justify='left',wraplength=wrap);alert_label.grid(row=2,column=2,sticky='w',pady=(4,0))
                    gear=None
                widgets=[w for w in (frame,pic,name,desc,state,profile_label,alert_label) if w is not None]
                for w in widgets:
                    w.bind('<Button-1>',lambda e,k=n:self.focus_item(k));w.bind('<Double-1>',lambda e,k=n:self.edit_index(k))
                self._bind_context(widgets+[check,gear],n)
        self.update_selection_count()
        self._scale_widget_spacing(self.cards);self.canvas.update_idletasks();self.canvas.yview_moveto(top)

    def update_selection_count(self):
        selected=sum(bool(i.get('selected')) for i in self.items)
        text=tr('selection_info',sel=selected,total=len(self.items))
        visible=self._visible_indices()
        if len(visible)!=len(self.items):text+=' · '+tr('filter_info',shown=len(visible),total=len(self.items))
        self.count.set(text)
        self.allvar.set(bool(visible) and all(self.items[i].get('selected') for i in visible))
    def focus_item(self,n):
        if self.busy:return
        old=self.active
        self.active=n
        if old in self.card_frames:
            self.card_frames[old].configure(highlightbackground=BORDER,highlightcolor=BORDER)
        if n in self.card_frames:
            self.card_frames[n].configure(highlightbackground=BLUE,highlightcolor=BLUE)
    def toggle(self,n,var):
        if self.busy:return
        self.items[n]['selected']=var.get()
        self.focus_item(n)
        self.save()
        self.update_selection_count()
    def mark_all(self):
        if self.busy:return
        value=self.allvar.get()
        for n in self._visible_indices():
            self.items[n]['selected']=value
            if n in self.checkvars:self.checkvars[n].set(value)
        self.save()
        self.update_selection_count()

    def select_filtered(self):
        if self.busy:return
        visible=self._visible_indices()
        if not visible:
            self._set_status(tr('empty_filter_title'));return
        for n in visible:
            self.items[n]['selected']=True
            if n in self.checkvars:self.checkvars[n].set(True)
        self.save();self.update_selection_count()
        self._set_status(tr('msg_filter_selected',count=len(visible)))

    def selected(self):
        if self.active is None or not 0<=self.active<len(self.items):messagebox.showinfo(tr('msg_select_item_title'),tr('msg_select_item'));return None
        return self.items[self.active]

    def add(self):
        if self.busy:return
        files=filedialog.askopenfilenames(title=tr('btn_add'),filetypes=[('Pacotes','*.exe *.msi *.zip *.7z *.rar *.tar *.gz *.bz2 *.xz'),('Todos','*.*')])
        if files:self._add_paths([Path(f) for f in files])

    def add_folder(self):
        if self.busy:return
        folder=filedialog.askdirectory(title=tr('dlg_add_folder_title'))
        if not folder:return
        root=Path(folder)
        try:
            files=sorted((p for p in root.rglob('*') if p.is_file() and p.suffix.lower() in ARCHIVES+('.exe','.msi')),key=lambda p:str(p).lower())
        except OSError as exc:
            messagebox.showerror(tr('add_folder_title'),str(exc));return
        if not files:
            messagebox.showinfo(tr('add_folder_title'),tr('add_folder_none'));return
        self._add_paths(files)

    def _new_menu(self,parent=None):
        """Menu nativo com as cores fixas do tema ativo."""
        t=THEME
        return tk.Menu(
            parent or self,tearoff=False,bd=0,activeborderwidth=0,relief='flat',
            bg=t['menu_bg'],fg=t['menu_fg'],activebackground=t['menu_active_bg'],
            activeforeground=t['menu_active_fg'],disabledforeground=t['faint'],
            selectcolor=t['menu_active_bg'],font=ui.font_tuple(self.fonts,'ui',10),
        )

    def _short_name(self,text,limit=44):
        text=str(text or '')
        return text if len(text)<=limit else text[:max(1,limit-1)]+'…'

    def _current_item(self):
        if self.active is None or not 0<=self.active<len(self.items):return None
        return self.items[self.active]

    # ---------- atalhos de teclado ----------
    def _bind_shortcuts(self):
        """Atalhos ficam na janela principal e não interferem em diálogos/campos."""
        self.bind('<Control-b>',lambda e:self._shortcut(e,self.backup_catalog))
        self.bind('<Control-i>',lambda e:self._shortcut(e,self.import_catalog))
        self.bind('<Control-l>',lambda e:self._shortcut(e,self.open_logs_folder))
        self.bind('<Control-e>',lambda e:self._shortcut(e,self.edit))
        self.bind('<Control-z>',lambda e:self._shortcut(e,self.undo_remove))
        self.bind('<Delete>',lambda e:self._shortcut(e,self._remove_selected_silent))
        self.bind('<F1>',lambda e:self._shortcut(e,self.open_help))
        self.bind('<Alt-m>',lambda e:self._shortcut(e,self.more_menu_from_keyboard))
        self.bind('<Control-f>',lambda e:self._shortcut(e,self.focus_search))
        self.bind('<Left>',lambda e:self._shortcut(e,lambda:self._navigate_cards(-1)))
        self.bind('<Right>',lambda e:self._shortcut(e,lambda:self._navigate_cards(1)))
        self.bind('<Up>',lambda e:self._shortcut(e,lambda:self._navigate_cards(-self._nav_columns())))
        self.bind('<Down>',lambda e:self._shortcut(e,lambda:self._navigate_cards(self._nav_columns())))
        self.bind('<space>',lambda e:self._shortcut(e,self._toggle_active))
        self.bind('<Return>',self._return_shortcut)

    def _shortcut(self,event,action):
        if not self._shortcut_context_ok():return None
        action()
        return 'break'

    def _shortcut_context_ok(self):
        try:
            focus=self.focus_get()
            if focus is None:return True
            if focus.winfo_toplevel() is not self:return False
            if isinstance(focus,(tk.Entry,tk.Text,tk.Spinbox,ttk.Entry,ttk.Combobox)):return False
            return True
        except (tk.TclError,KeyError,AttributeError):
            return False

    def more_menu_from_keyboard(self):
        self.more_menu(anchor='button')

    def _remove_selected_silent(self):
        if self.busy or self._current_item() is None:return
        self.remove()

    def _edit_active_silent(self):
        if self.busy or self._current_item() is None:return
        self.edit()

    def _return_shortcut(self,event):
        if isinstance(self.focus_get(),ui.PillButton):return None
        return self._shortcut(event,self._edit_active_silent)

    def _nav_columns(self):
        if self.interface_mode=='advanced' and self.view_mode=='compact':return 1
        return max(1,self.columns)

    def _navigate_cards(self,step):
        if self.busy:return
        visible=self._visible_indices()
        if not visible:return
        if self.active not in visible:
            self.focus_item(visible[0]);return
        index=visible.index(self.active)
        self.focus_item(visible[(index+step)%len(visible)])

    def _toggle_active(self):
        if self.busy:return
        visible=self._visible_indices()
        if not visible:return
        if self.active not in visible:
            self.focus_item(visible[0]);return
        item=self.items[self.active];item['selected']=not bool(item.get('selected'))
        if self.active in self.checkvars:self.checkvars[self.active].set(bool(item.get('selected')))
        self.save();self.update_selection_count()

    # ---------- barra de status e feedback ----------
    def _invoke_status_action(self):
        if self.busy or not self._status_action:return
        callback=self._status_action[1]
        if callable(callback):callback()

    def _refresh_status_buttons(self):
        undo=getattr(self,'undo_btn',None);action=getattr(self,'status_action_btn',None)
        if undo is not None and undo.winfo_exists():
            if self._last_removed:
                undo.configure(state='disabled' if self.busy else 'normal');undo.grid()
            else:undo.grid_remove()
        if action is not None and action.winfo_exists():
            if self._status_action:
                text,_callback=self._status_action
                action.configure(text=text,state='disabled' if self.busy else 'normal');action.grid()
            else:action.grid_remove()

    def _set_status(self,message,action_text=None,action_command=None):
        self.info.set(message)
        self._status_action=(action_text,action_command) if action_text and callable(action_command) else None
        self._refresh_status_buttons()

    def _clear_undo(self):
        self._last_removed=None
        self._refresh_status_buttons()

    def _clear_status_action(self):
        self._status_action=None
        self._refresh_status_buttons()

    def _copy_to_clipboard(self,text):
        self.clipboard_clear();self.clipboard_append(str(text));self.update_idletasks()

    def _open_folder(self,folder):
        try:
            target=Path(folder);target.mkdir(parents=True,exist_ok=True);os.startfile(target)
            return True
        except OSError as exc:
            messagebox.showerror(tr('msg_dest_title'),str(exc));return False

    def open_logs_folder(self):
        try:
            LOGS.mkdir(parents=True,exist_ok=True);os.startfile(LOGS)
            self._set_status(tr('msg_logs_opened'))
        except OSError as exc:messagebox.showerror(tr('log_title'),str(exc))

    def open_data_folder(self):
        try:
            ROOT.mkdir(parents=True,exist_ok=True);os.startfile(ROOT)
            self._set_status(tr('msg_data_opened'))
        except OSError as exc:messagebox.showerror(tr('msg_dest_title'),str(exc))

    # ---------- backups automáticos, restauração e desfazer ----------
    def _create_auto_backup(self,reason):
        stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
        try:
            BACKUPS.mkdir(parents=True,exist_ok=True)
            target=BACKUPS/f'catalogo-{stamp}-{reason}.json'
            write_json(target,self._items_for_storage())
            files=sorted((p for p in BACKUPS.glob('catalogo-*.json') if '-manual-' not in p.name),key=lambda p:p.stat().st_mtime,reverse=True)
            for old in files[MAX_AUTO_BACKUPS:]:
                try:old.unlink()
                except OSError:pass
            return target
        except cripto.VaultCancelled:
            return None
        except cripto.VaultError as exc:
            messagebox.showerror(tr('vault_title'),tr('vault_generic_error',exc=str(exc)));return None
        except (OSError,TypeError,ValueError) as exc:
            messagebox.showerror(tr('msg_auto_backup_error_title'),tr('msg_auto_backup_error',exc=str(exc)))
            return None

    def _latest_auto_backup(self):
        try:
            files=[p for p in BACKUPS.glob('catalogo-*.json') if p.is_file()]
            return max(files,key=lambda p:p.stat().st_mtime) if files else None
        except OSError:return None

    def _backup_time(self,path):
        try:return datetime.datetime.fromtimestamp(path.stat().st_mtime).strftime('%d/%m/%Y %H:%M:%S')
        except OSError:return '—'

    def restore_latest_backup(self):
        if self.busy:return
        latest=self._latest_auto_backup()
        if latest is None:
            messagebox.showinfo(tr('msg_restore_backup_title'),tr('msg_restore_backup_none'));return
        when=self._backup_time(latest)
        if not messagebox.askyesno(tr('msg_restore_backup_title'),tr('msg_restore_backup_confirm',when=when,path=str(latest))):return
        return self._restore_backup_file(latest,when=when)

    def _restore_backup_file(self,path,when=None):
        if self.busy:return False
        path=Path(path);when=when or self._backup_time(path)
        try:
            data=services.read_backup(path)
        except Exception as exc:
            messagebox.showerror(tr('msg_restore_backup_error_title'),tr('msg_restore_backup_invalid',exc=str(exc)));return False
        prepared=self._prepare_loaded_items(data,require_vault=True)
        if prepared is None:return False
        if self._create_auto_backup('antes-restauracao') is None:return False
        self.items=prepared;self.active=None
        self._clear_undo()
        if not self.save():return False
        self.refresh()
        self._set_status(tr('msg_restore_backup_done',when=when))
        return True

    def undo_remove(self):
        if self.busy or not self._last_removed:return False
        index,item=self._last_removed
        if not isinstance(item,dict):
            self._last_removed=None;self._refresh_status_buttons();return False
        try:index=max(0,min(int(index),len(self.items)))
        except (TypeError,ValueError):index=len(self.items)
        self.items.insert(index,item)
        self._last_removed=None
        self.active=index
        self.save();self.refresh()
        self._set_status(tr('msg_item_restored',name=self._short_name(item.get('name',''))))
        return True

    # ---------- ações de menu e contexto ----------
    def backup_catalog(self):
        if self.busy:return
        default_name=f"catalogo-central-backup-{datetime.datetime.now().strftime('%Y%m%d-%H%M%S')}.json"
        path=filedialog.asksaveasfilename(
            title=tr('dlg_backup_save_title'),initialfile=default_name,defaultextension='.json',
            filetypes=[(tr('filetype_json'),'*.json')],
        )
        if not path:return
        target=Path(path)
        try:
            payload=self._items_for_storage()
            write_json(target,payload)
        except cripto.VaultCancelled:return
        except Exception as exc:
            messagebox.showerror(tr('msg_backup_error_title'),tr('msg_backup_error',exc=str(exc)));return
        folder=target.parent
        self._set_status(tr('msg_backup_saved',name=target.name),action_text=tr('btn_open_folder'),action_command=lambda p=folder:self._open_folder(p))

    def import_catalog(self):
        if self.busy:return
        path=filedialog.askopenfilename(title=tr('dlg_import_open_title'),filetypes=[(tr('filetype_json'),'*.json')])
        if not path:return
        try:
            with open(path,'r',encoding='utf-8') as f:new_items=json.load(f)
            if not isinstance(new_items,list):raise ValueError('O arquivo não contém uma lista de programas válida.')
        except Exception as exc:
            messagebox.showerror(tr('msg_import_error_title'),tr('msg_import_invalid',exc=str(exc)));return
        response=messagebox.askyesnocancel(tr('msg_import_title'),tr('msg_import_question'))
        if response is None:return
        if not response and not messagebox.askyesno(tr('msg_import_confirm_title'),tr('msg_import_confirm')):return
        prepared=self._prepare_loaded_items(new_items,require_vault=True)
        if prepared is None:return
        new_items=prepared
        if self._create_auto_backup('antes-importar') is None:return
        try:shutil.copy2(self.catalog_path,self.catalog_path.with_suffix('.bak'))
        except Exception:pass
        self._clear_undo()
        if response:
            current_sources={item.get('source') for item in self.items if isinstance(item,dict)}
            added_count=0
            for item in new_items:
                if isinstance(item,dict) and item.get('source') not in current_sources:
                    self.items.append(item);current_sources.add(item.get('source'));added_count+=1
            message=tr('msg_import_merged',count=added_count)
        else:
            self.items=new_items;message=tr('msg_import_replaced')
        self.save();self.active=None;self.refresh();self._set_status(message)

    def _build_more_menu(self):
        t=THEME
        m=self._new_menu()
        catalog=self._new_menu(m)
        item_menu=self._new_menu(m)
        help_menu=self._new_menu(m)
        tools=self._new_menu(m) if self.interface_mode=='advanced' else None
        item_node=self._current_item()
        label=tr('menu_item',name=self._short_name(item_node.get('name',''),34)) if item_node is not None else tr('menu_item_none')
        idle=not self.busy
        catalog.add_command(label=tr('menu_backup'),accelerator='Ctrl+B',command=self.backup_catalog,state='normal' if idle else 'disabled')
        catalog.add_command(label=tr('menu_import'),accelerator='Ctrl+I',command=self.import_catalog,state='normal' if idle else 'disabled')
        latest=self._latest_auto_backup()
        catalog.add_command(label=tr('menu_restore_backup'),command=self.restore_latest_backup,state='normal' if idle and latest is not None else 'disabled')
        catalog.add_command(label=tr('menu_add_folder'),command=self.add_folder,state='normal' if idle else 'disabled')
        catalog.add_separator()
        catalog.add_command(label=tr('menu_change_root'),command=self.choose_root,state='normal' if idle else 'disabled')
        if self.interface_mode=='advanced':
            catalog.add_command(label=tr('menu_open_data'),command=self.open_data_folder)
        catalog.add_command(label=tr('menu_open_logs'),accelerator='Ctrl+L',command=self.open_logs_folder)
        if self.interface_mode=='advanced':
            catalog.add_separator()
            catalog.add_command(label=tr('menu_open_catalog'),command=self.open_catalog,state='normal' if idle else 'disabled')
            catalog.add_command(label=tr('menu_save_catalog_as'),command=self.save_catalog_as,state='normal' if idle else 'disabled')
        m.add_cascade(label=tr('menu_catalog'),menu=catalog)
        if item_node is not None and idle:
            item_menu.add_command(label=tr('ctx_configure'),accelerator='Ctrl+E',command=self.edit)
            item_menu.add_command(label=tr('ctx_open_item_folder'),command=self.open_destination)
            item_menu.add_command(label=tr('menu_create_shortcuts'),command=self.shortcuts,state='normal' if (item_node.get('desktop') or item_node.get('startmenu')) else 'disabled')
            item_menu.add_separator()
            item_menu.add_command(label=tr('menu_remove'),accelerator='Delete',command=self.remove,foreground=t['error'],activeforeground=t['error'])
            m.add_cascade(label=label,menu=item_menu)
        else:
            placeholder=tr('ctx_select_hint') if item_node is None else tr('status_processing')
            item_menu.add_command(label=placeholder,state='disabled')
            m.add_cascade(label=label,menu=item_menu,state='disabled')
        if tools is not None:
            state='normal' if idle else 'disabled'
            tools.add_command(label=tr('menu_simulate'),command=self.simulate_selected,state=state)
            tools.add_command(label=tr('menu_history'),command=self.open_history,state=state)
            tools.add_command(label=tr('menu_backups_center'),command=self.open_backups_center,state=state)
            tools.add_command(label=tr('menu_log_viewer'),command=self.open_log_viewer,state='normal')
            tools.add_separator()
            tools.add_command(label=tr('menu_kits'),command=self.open_kits,state=state)
            tools.add_command(label=tr('menu_profiles'),command=self.open_profiles_manager,state='normal')
            tools.add_command(label=tr('menu_export_report'),command=self.export_report,state=state)
            tools.add_separator()
            tools.add_command(label=tr('menu_check_updates'),command=self.check_updates,state='normal')
            m.add_cascade(label=tr('menu_tools'),menu=tools)
        help_menu.add_command(label=tr('menu_keyboard_shortcuts'),accelerator='F1',command=self.open_help)
        help_menu.add_command(label=tr('menu_tutorial'),command=self.open_tutorial)
        help_menu.add_command(label=tr('menu_advanced_tutorial'),command=lambda:self.open_tutorial(advanced=True))
        help_menu.add_separator()
        help_menu.add_command(label=tr('menu_about'),command=self.open_about)
        m.add_cascade(label=tr('menu_help'),menu=help_menu)
        m._submenus=(catalog,item_menu,tools,help_menu) if tools is not None else (catalog,item_menu,help_menu)
        return m

    def more_menu(self,anchor=None):
        if not self.winfo_exists():return
        m=self._build_more_menu()
        if anchor=='button' and getattr(self,'more_options_btn',None) is not None and self.more_options_btn.winfo_exists():
            b=self.more_options_btn;x=b.winfo_rootx();y=b.winfo_rooty()+b.winfo_height()+2
        else:
            x=self.winfo_pointerx();y=self.winfo_pointery()
        try:m.tk_popup(x,y)
        finally:m.grab_release()

    def _build_item_context_menu(self,index):
        t=THEME;m=self._new_menu()
        if index is None or not 0<=index<len(self.items):return m
        item=self.items[index]
        m.add_command(label=tr('ctx_configure'),accelerator='Ctrl+E',command=self.edit)
        m.add_command(label=tr('ctx_open_item_folder'),command=self.open_destination)
        m.add_command(label=tr('ctx_reveal_source'),command=self.reveal_source)
        m.add_command(label=tr('ctx_copy_source'),command=lambda i=index:self.copy_source_path(i))
        m.add_command(label=tr('ctx_create_shortcuts'),command=self.shortcuts,state='normal' if (item.get('desktop') or item.get('startmenu')) else 'disabled')
        m.add_separator()
        manual_order=(self.interface_mode!='advanced') or self.sort_mode=='manual'
        m.add_command(label=tr('ctx_move_up'),command=lambda:self.move_item(-1),state='normal' if manual_order and index>0 else 'disabled')
        m.add_command(label=tr('ctx_move_down'),command=lambda:self.move_item(1),state='normal' if manual_order and index<len(self.items)-1 else 'disabled')
        m.add_separator()
        m.add_command(label=tr('ctx_remove'),accelerator='Delete',command=self.remove,foreground=t['error'],activeforeground=t['error'])
        return m

    def item_context_menu(self,index,x_root,y_root):
        if self.busy or index is None or not 0<=index<len(self.items):return
        m=self._build_item_context_menu(index)
        try:m.tk_popup(x_root,y_root)
        finally:m.grab_release()

    def move_item(self,delta):
        if self.busy:return
        item=self._current_item()
        if item is None:return
        old=self.active;new=old+delta
        if new<0 or new>=len(self.items):return
        self.items[old],self.items[new]=self.items[new],self.items[old]
        self.active=new
        self._clear_undo()
        self.save();self.refresh()
        self._set_status(tr('msg_moved_up' if delta<0 else 'msg_moved_down',name=self._short_name(item.get('name',''))))

    def copy_source_path(self,index=None):
        if index is None:index=self.active
        if index is None or not 0<=index<len(self.items):return
        self._copy_to_clipboard(self.items[index].get('source',''))
        self._set_status(tr('msg_source_copied'))

    def reveal_source(self):
        item=self._current_item()
        if item is None:return
        source=str(item.get('source','')).strip()
        if not source:return
        path=Path(source)
        try:
            if path.is_file():
                subprocess.Popen(['explorer.exe','/select,',str(path)])
                self._set_status(tr('msg_source_opened'))
            elif path.parent.is_dir():
                os.startfile(path.parent)
                self._set_status(tr('msg_source_folder_opened'))
            else:
                messagebox.showinfo(tr('msg_source_title'),tr('msg_source_missing',path=str(path)))
        except OSError as exc:messagebox.showerror(tr('msg_source_title'),str(exc))

    def remove(self):
        if self.busy:return
        item=self._current_item()
        if item is None:return
        if not messagebox.askyesno(tr('msg_remove_title'),tr('msg_remove_confirm',name=item['name'])):return
        if self._create_auto_backup('antes-remover') is None:return
        index=self.active
        removed=self.items.pop(index)
        self.active=None
        self._last_removed=(index,removed)
        self.save();self.refresh()
        self._set_status(tr('msg_item_removed',name=self._short_name(removed.get('name',''))))

    def open_destination(self):
        item=self._current_item()
        if item is None:return
        raw=str(item.get('dest','')).strip()
        if not raw or not Path(raw).is_dir():return messagebox.showinfo(tr('msg_dest_title'),tr('msg_dest_not_exists'))
        try:os.startfile(Path(raw));self._set_status(tr('msg_item_folder_opened'))
        except OSError as exc:messagebox.showerror(tr('msg_dest_title'),str(exc))

    def open_root(self):
        try:
            self.base.mkdir(parents=True,exist_ok=True);os.startfile(self.base)
            self._set_status(tr('msg_root_opened'))
        except OSError as exc:messagebox.showerror(tr('msg_root_title'),str(exc))

    def shortcuts(self):
        if self.busy:return
        item=self._current_item()
        if item is None:return
        if not(item.get('desktop') or item.get('startmenu')):return messagebox.showinfo(tr('msg_shortcuts_title'),tr('msg_shortcuts_config'))
        if not messagebox.askyesno(tr('msg_shortcuts_title'),tr('msg_shortcuts_confirm',name=item['name'])):return
        try:create_shortcuts(item);messagebox.showinfo(tr('msg_shortcuts_title'),tr('msg_shortcuts_ok'))
        except Exception as exc:messagebox.showerror(tr('msg_shortcuts_title'),str(exc))

    def choose_root(self):
        if self.busy:return
        answer=messagebox.askyesnocancel(tr('msg_root_title'),tr('msg_root_question',path=str(Path.home()/'ProgramasExtraidos'),current=str(self.base)))
        if answer is None:return
        if answer:newbase=Path.home()/'ProgramasExtraidos';settings={'mode':'default'}
        else:
            folder=filedialog.askdirectory(title=tr('dlg_choose_root_title'),initialdir=str(self.base if self.base.is_dir() else Path.home()))
            if not folder:return
            newbase=Path(folder).resolve();settings={'mode':'custom','path':str(newbase)}
        if self._create_auto_backup('antes-pasta-raiz') is None:return
        oldbase=self.base.resolve()
        try:newbase.mkdir(parents=True,exist_ok=True);write_json(SETTINGS,settings)
        except OSError as exc:return messagebox.showerror(tr('msg_root_title'),str(exc))
        self._clear_undo()
        self.base=newbase;self.root_text.set(self._root_caption());affected=[]
        if oldbase!=newbase.resolve():
            for i in self.items:
                try:
                    rel=Path(i.get('dest','')).resolve().relative_to(oldbase)
                    if rel.parts:affected.append((i,rel))
                except (ValueError,OSError):pass
        if affected and messagebox.askyesno(tr('msg_update_dest_title'),tr('msg_update_dest_question',count=len(affected))):
            for i,rel in affected:i['dest']=str(newbase/rel)
            self.save();self.refresh()
        self._set_status(tr('msg_root_changed'))

    # ---------- ajuda, sobre e diagnóstico ----------
    def _open_url(self,url):
        try:webbrowser.open(url)
        except Exception as exc:messagebox.showerror(tr('about_window_title'),str(exc))

    def _center_dialog(self,window,min_width=560):
        window.update_idletasks()
        width=max(min_width,window.winfo_reqwidth()+16)
        height=window.winfo_reqheight()+8
        x=self.winfo_rootx()+max(0,(self.winfo_width()-width)//2)
        y=self.winfo_rooty()+max(0,(self.winfo_height()-height)//3)
        window.geometry(f'{width}x{height}+{x}+{y}')

    def open_help(self):
        fonts=self.fonts;tokens=THEME
        w=tk.Toplevel(self);w.title(tr('help_window_title'));w.configure(bg=BG);w.resizable(False,False);w.transient(self);w.grab_set();self._style_dialog(w)
        w.bind('<Escape>',lambda e:w.destroy())
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=26,pady=22)
        tk.Label(wrap,text=tr('help_window_title'),bg=BG,fg=TEXT,font=ui.font_tuple(fonts,'display',19,'bold')).pack(anchor='w')
        tk.Label(wrap,text=tr('help_intro'),bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',10)).pack(anchor='w',pady=(4,14))
        grid=tk.Frame(wrap,bg=BG);grid.pack(fill='x')
        grid.columnconfigure(1,weight=1)
        shortcuts=[('Ctrl+B','help_backup'),('Ctrl+I','help_import'),('Ctrl+L','help_logs'),('Ctrl+E','help_configure'),('Ctrl+F','help_search'),('Delete','help_remove'),('Ctrl+Z','help_undo'),(tr('key_arrows'),'help_navigate'),(tr('key_space'),'help_toggle'),('Enter','help_edit'),('Alt+M','help_more'),('F1','help_this')]
        for row,(keys,key) in enumerate(shortcuts):
            tk.Label(grid,text=keys,bg=tokens['accent_soft'],fg=tokens['on_accent_soft'],font=ui.font_tuple(fonts,'mono',9,'bold'),padx=10,pady=4).grid(row=row,column=0,sticky='w',pady=4,padx=(0,16))
            tk.Label(grid,text=tr(key),bg=BG,fg=TEXT,font=ui.font_tuple(fonts,'ui',10),anchor='w',justify='left',wraplength=390).grid(row=row,column=1,sticky='w',pady=4)
        tk.Label(wrap,text=tr('help_section_mouse'),bg=BG,fg=BLUE,font=ui.font_tuple(fonts,'ui',9,'bold')).pack(anchor='w',pady=(14,4))
        tk.Label(wrap,text='•  '+tr('help_mouse_context'),bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',10),anchor='w',justify='left',wraplength=520).pack(anchor='w',pady=2)
        tk.Label(wrap,text='•  '+tr('help_mouse_double'),bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',10),anchor='w',justify='left',wraplength=520).pack(anchor='w',pady=2)
        footer=tk.Frame(wrap,bg=BG);footer.pack(fill='x',pady=(18,0))
        self.button(footer,tr('help_btn_tutorial'),lambda:(w.destroy(),self.open_tutorial()),height=36).pack(side='left')
        self.button(footer,tr('tutorial_advanced_help_btn'),lambda:(w.destroy(),self.open_tutorial(advanced=True)),height=36).pack(side='left',padx=(8,0))
        self.button(footer,tr('btn_close'),w.destroy,primary=True,height=36).pack(side='right')
        self._center_dialog(w,min_width=720)

    def open_about(self):
        fonts=self.fonts;tokens=THEME
        w=tk.Toplevel(self);w.title(tr('about_window_title'));w.configure(bg=BG);w.resizable(False,False);w.transient(self);w.grab_set();self._style_dialog(w)
        w.bind('<Escape>',lambda e:w.destroy())
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=26,pady=22)
        head=tk.Frame(wrap,bg=BG);head.pack(fill='x')
        ui.create_brand_mark(head,tokens,size=54,bg=BG).pack(side='left',padx=(0,14))
        ht=tk.Frame(head,bg=BG);ht.pack(side='left',fill='x',expand=True)
        title_row=tk.Frame(ht,bg=BG);title_row.pack(anchor='w')
        tk.Label(title_row,text=tr('header_title'),bg=BG,fg=TEXT,font=ui.font_tuple(fonts,'display',18,'bold')).pack(side='left')
        tk.Label(title_row,text='v'+VERSION,bg=tokens['accent_soft'],fg=tokens['on_accent_soft'],font=ui.font_tuple(fonts,'ui',9,'bold'),padx=8,pady=2).pack(side='left',padx=(10,0),pady=(2,0))
        tk.Label(ht,text=tr('header_subtitle'),bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',10),justify='left',anchor='w',wraplength=450).pack(anchor='w',pady=(3,0))
        card=tk.Frame(wrap,bg=tokens['surface'],highlightthickness=1,highlightbackground=BORDER)
        card.pack(fill='x',pady=(16,12));card.columnconfigure(1,weight=1)
        rows=[(tr('about_version_label'),'v'+VERSION),(tr('about_license_label'),'MIT  ·  © 2026 Miguel156')]
        for row,(label,value) in enumerate(rows):
            tk.Label(card,text=label,bg=tokens['surface'],fg=MUTED,font=ui.font_tuple(fonts,'ui',10)).grid(row=row,column=0,sticky='w',padx=(14,22),pady=(11,4))
            tk.Label(card,text=value,bg=tokens['surface'],fg=TEXT,font=ui.font_tuple(fonts,'ui',10,'bold')).grid(row=row,column=1,sticky='w',padx=(0,14),pady=(11,4))
        tk.Label(card,text=tr('about_ai_note'),bg=tokens['surface'],fg=MUTED,font=ui.font_tuple(fonts,'ui',9),justify='left',anchor='w',wraplength=480).grid(row=len(rows),column=0,columnspan=2,sticky='w',padx=14,pady=(6,11))
        links=tk.Frame(wrap,bg=BG);links.pack(fill='x',pady=(0,10))
        repo_url='https://github.com/Miguel156/Automate-Installation-Center'
        self.button(links,tr('about_repo'),lambda:self._open_url(repo_url),height=34).pack(side='left',padx=(0,8))
        self.button(links,tr('about_issues'),lambda:self._open_url(repo_url+'/issues'),height=34).pack(side='left')
        feedback=tk.StringVar(value='')
        tk.Label(wrap,textvariable=feedback,bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',9),anchor='w').pack(fill='x',pady=(0,6))
        footer=tk.Frame(wrap,bg=BG);footer.pack(fill='x')
        def copy_diag():
            self._copy_diagnostics();feedback.set(tr('about_copied'))
        self.button(footer,tr('about_copy_diag'),copy_diag,height=34).pack(side='left')
        self.button(footer,tr('about_third_party'),open_licenses,height=34).pack(side='left',padx=(8,0))
        self.button(footer,tr('btn_check_updates'),lambda:self.check_updates(parent=w),height=34).pack(side='left',padx=(8,0))
        self.button(footer,tr('btn_close'),w.destroy,primary=True,height=36).pack(side='right')
        self._center_dialog(w,min_width=620)

    def _diagnostics_text(self):
        try:
            import platform
            windows=platform.platform()
        except Exception:windows='unknown'
        try:
            import PIL
            pillow=getattr(PIL,'__version__','unknown')
        except Exception:pillow='unavailable'
        engine='unknown'
        manifest_path=Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parent))/'build_manifest.json'
        try:
            manifest=json.loads(manifest_path.read_text(encoding='utf-8'))
            engine=str(manifest.get('engine','unknown'))
        except Exception:
            try:engine='7-Zip disponível' if Path(find7z()).is_file() else '7-Zip não encontrado'
            except Exception:engine='7-Zip não encontrado'
        try:backup_count=len(list(BACKUPS.glob('catalogo-*.json')))
        except OSError:backup_count=0
        selected=sum(1 for i in self.items if i.get('selected'))
        lines=[
            f'Central de Instalação v{VERSION} — diagnóstico',
            f'Theme: {THEME_NAME} | Language: {CURRENT_LANG}',
            f'Interface: {self.interface_mode} | View: {self.view_mode} | Sort: {self.sort_mode}',
            f'Password vault: AES-256-GCM + Argon2id | configured: {cripto.vault_exists(VAULT_FILE)} | unlocked: {bool(self._vault_key)}',
            f'OS: {windows}',
            f'Python: {sys.version.split()[0]} | frozen: {bool(getattr(sys,"frozen",False))} | Tk: {self.tk.call("info","patchlevel")}',
            f'Pillow: {pillow}',
            f'7-Zip: {engine}',
            f'Catalog: {len(self.items)} item(s), {selected} selected',
            f'Automatic backups: {backup_count}',
        ]
        return '\n'.join(lines)

    def _copy_diagnostics(self):
        text=self._diagnostics_text()
        self._copy_to_clipboard(text)
        return text

    # ---------- tutorial, boas-vindas e tour guiado ----------
    def _maybe_show_first_run_tutorial(self):
        if getattr(self,'_tutorial_welcome_checked',False) or not self.winfo_exists():return
        self._tutorial_welcome_checked=True
        if tutorial_welcome_seen():return
        if self.busy or any(isinstance(w,tk.Toplevel) and w.winfo_exists() for w in self.winfo_children()):
            self._tutorial_welcome_checked=False
            self.after(1200,self._maybe_show_first_run_tutorial)
            return
        self.open_tutorial(first_run=True)

    def _center_sized_dialog(self,window,width,height):
        window.update_idletasks()
        sw=self.winfo_screenwidth();sh=self.winfo_screenheight()
        width=max(460,min(int(width),max(460,sw-30)))
        height=max(340,min(int(height),max(340,sh-60)))
        x=self.winfo_rootx()+max(0,(self.winfo_width()-width)//2)
        y=self.winfo_rooty()+max(0,(self.winfo_height()-height)//2)
        x=max(0,min(x,max(0,sw-width-8)))
        y=max(0,min(y,max(0,sh-height-50)))
        geom=f'{width}x{height}+{x}+{y}'
        window._last_geometry=geom
        window.geometry(geom)
        def reapply_geometry():
            try:
                if window.winfo_exists():window.geometry(geom)
            except tk.TclError:pass
        window.after(60,reapply_geometry)
        window.after(240,reapply_geometry)
        return width,height

    def open_tutorial(self,first_run=False,advanced=False):
        existing=getattr(self,'_tutorial_window',None)
        if existing is not None and existing.winfo_exists():
            existing.lift();existing.focus_force();return
        if getattr(self,'_tour_window',None) is not None and self._tour_window.winfo_exists():return
        fonts=self.fonts;tokens=THEME
        window_title=tr('tutorial_advanced_window_title' if advanced else 'tutorial_window_title')
        subtitle=tr('tutorial_advanced_subtitle' if advanced else 'tutorial_subtitle')
        w=tk.Toplevel(self);w.title(window_title);w.configure(bg=BG);w.transient(self);w.resizable(False,False);self._style_dialog(w);w.grab_set()
        self._tutorial_window=w
        def close_tutorial(start_tour=False):
            if w is not self._tutorial_window or not w.winfo_exists():return
            err=mark_tutorial_welcome_seen()
            self._tutorial_window=None
            self._stop_tutorial_lock()
            try:w.grab_release()
            except tk.TclError:pass
            w.destroy()
            if start_tour:
                self.after(120,self.start_guided_tour)
            elif err is not None:
                messagebox.showwarning(tr('tutorial_seen_error_title'),tr('tutorial_saved_error',exc=str(err)))
        w.protocol('WM_DELETE_WINDOW',lambda:close_tutorial(False))
        w.bind('<Escape>',lambda e:close_tutorial(False))
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=26,pady=(20,18))
        head=tk.Frame(wrap,bg=BG);head.pack(fill='x')
        ui.create_brand_mark(head,tokens,size=54,bg=BG).pack(side='left',padx=(0,14))
        ht=tk.Frame(head,bg=BG);ht.pack(side='left',fill='x',expand=True)
        title_row=tk.Frame(ht,bg=BG);title_row.pack(anchor='w')
        tk.Label(title_row,text=window_title,bg=BG,fg=TEXT,font=ui.font_tuple(fonts,'display',19,'bold')).pack(side='left')
        tk.Label(title_row,text='v'+VERSION,bg=tokens['accent_soft'],fg=tokens['on_accent_soft'],font=ui.font_tuple(fonts,'ui',9,'bold'),padx=8,pady=2).pack(side='left',padx=(10,0),pady=(2,0))
        tk.Label(ht,text=subtitle,bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',10),justify='left',anchor='w',wraplength=680).pack(anchor='w',pady=(4,0))
        tk.Frame(wrap,bg=BORDER,height=1).pack(fill='x',pady=(14,0))
        footer_card=tk.Frame(wrap,bg=tokens['surface'],highlightthickness=1,highlightbackground=BORDER)
        footer_card.pack(side='bottom',fill='x',pady=(10,0))
        f_inner=tk.Frame(footer_card,bg=tokens['surface']);f_inner.pack(fill='x',padx=16,pady=(12,12))
        tk.Label(f_inner,text=tr('tutorial_question_first' if first_run else 'tutorial_question_again'),bg=tokens['surface'],fg=TEXT,font=ui.font_tuple(fonts,'display',12,'bold'),anchor='w',justify='left',wraplength=760).pack(anchor='w')
        tk.Label(f_inner,text=tr('tutorial_question_hint'),bg=tokens['surface'],fg=MUTED,font=ui.font_tuple(fonts,'ui',9),anchor='w',justify='left',wraplength=760).pack(anchor='w',pady=(4,10))
        actions=tk.Frame(f_inner,bg=tokens['surface']);actions.pack(fill='x')
        self.button(actions,tr('tutorial_btn_no' if first_run else 'btn_close'),lambda:close_tutorial(False),height=36).pack(side='left')
        start_btn=self.button(actions,tr('tutorial_btn_start'),lambda:close_tutorial(True),primary=True,height=38)
        start_btn.pack(side='right')
        if self.busy:start_btn.configure(state='disabled')
        holder=tk.Frame(wrap,bg=BG);holder.pack(fill='both',expand=True,pady=(12,0))
        canvas=tk.Canvas(holder,bg=BG,highlightthickness=0)
        scroll=ttk.Scrollbar(holder,orient='vertical',command=canvas.yview)
        canvas.configure(yscrollcommand=scroll.set)
        scroll.pack(side='right',fill='y');canvas.pack(side='left',fill='both',expand=True)
        body=tk.Frame(canvas,bg=BG);window=canvas.create_window((0,0),window=body,anchor='nw')
        body.bind('<Configure>',lambda e:canvas.configure(scrollregion=canvas.bbox('all')))
        canvas.bind('<Configure>',lambda e:canvas.itemconfigure(window,width=e.width))
        width=min(920,max(620,self.winfo_screenwidth()-100));height=min(780,max(480,self.winfo_screenheight()-120))
        wrap_text=max(420,width-220)
        for i,sec in enumerate(tutorial_sections(advanced=advanced),1):
            card=tk.Frame(body,bg=tokens['surface'],highlightthickness=1,highlightbackground=BORDER)
            card.pack(fill='x',pady=(0,10))
            tk.Frame(card,bg=tokens['accent'],width=4).pack(side='left',fill='y')
            inner=tk.Frame(card,bg=tokens['surface']);inner.pack(side='left',fill='x',expand=True,padx=16,pady=(12,13))
            headrow=tk.Frame(inner,bg=tokens['surface']);headrow.pack(fill='x',anchor='w')
            tk.Label(headrow,text=f'{i:02d}',bg=tokens['accent_soft'],fg=tokens['on_accent_soft'],font=ui.font_tuple(fonts,'mono',9,'bold'),padx=8,pady=3).pack(side='left',padx=(0,10))
            tk.Label(headrow,text=sec['title'],bg=tokens['surface'],fg=TEXT,font=ui.font_tuple(fonts,'display',12,'bold'),anchor='w',justify='left',wraplength=wrap_text).pack(side='left',fill='x',expand=True)
            if sec.get('intro'):
                tk.Label(inner,text=sec['intro'],bg=tokens['surface'],fg=TEXT,font=ui.font_tuple(fonts,'ui',10),anchor='w',justify='left',wraplength=wrap_text).pack(anchor='w',pady=(8,4))
            for bullet in sec.get('bullets',[]):
                row=tk.Frame(inner,bg=tokens['surface']);row.pack(fill='x',pady=(3,0))
                tk.Label(row,text='•',bg=tokens['surface'],fg=BLUE,font=ui.font_tuple(fonts,'ui',10,'bold')).pack(side='left',anchor='n',padx=(2,8))
                tk.Label(row,text=bullet,bg=tokens['surface'],fg=MUTED,font=ui.font_tuple(fonts,'ui',10),anchor='w',justify='left',wraplength=wrap_text-20).pack(side='left',fill='x',expand=True)
        body.update_idletasks()
        canvas.configure(scrollregion=canvas.bbox('all'))
        def wheel(event):
            canvas.yview_scroll(-int(event.delta/120)*2,'units');return 'break'
        w.bind('<MouseWheel>',wheel)
        w.bind('<Prior>',lambda e:canvas.yview_scroll(-1,'pages'))
        w.bind('<Next>',lambda e:canvas.yview_scroll(1,'pages'))
        w.bind('<Home>',lambda e:canvas.yview_moveto(0))
        w.bind('<End>',lambda e:canvas.yview_moveto(1))
        self._center_sized_dialog(w,width,height)
        self._start_tutorial_lock(w,getattr(w,'_last_geometry',None))
        canvas.yview_moveto(0)
        w.lift();w.focus_force()

    def _tour_target_widget(self,key):
        mapping={
            'catalog_area':getattr(self,'_catalog_area',None),
            'add':getattr(self,'_toolbar_actions',{}).get('add'),
            'configure':getattr(self,'_toolbar_actions',{}).get('configure'),
            'run':getattr(self,'run',None),
            'more':getattr(self,'more_options_btn',None),
            'statusbar':getattr(self,'_statusbar',None),
            'header':getattr(self,'_header',None),
        }
        widget=mapping.get(key)
        if widget is not None and widget.winfo_exists():return widget
        return None

    def start_guided_tour(self):
        if self.busy:return
        if getattr(self,'_tour_window',None) is not None and self._tour_window.winfo_exists():return
        steps=tour_steps()
        if not steps:return
        self._lock_main_window(topmost=False)
        self._tour_geometry=None
        self._tour_lock_after=None
        self._tour_steps_list=steps;self._tour_index=0
        fonts=self.fonts;tokens=THEME
        w=tk.Toplevel(self);w.withdraw();w.title(tr('tour_window_title'));w.configure(bg=BG);w.resizable(False,False);w.transient(self);self._style_dialog(w)
        self._tour_window=w
        w.protocol('WM_DELETE_WINDOW',lambda:self._end_guided_tour(cancelled=True))
        w.bind('<Escape>',lambda e:self._end_guided_tour(cancelled=True))
        w.bind('<Left>',lambda e:self._tour_go(-1))
        w.bind('<Right>',lambda e:self._tour_go(1))
        w.bind('<Configure>',self._on_tour_configure,add='+')
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=22,pady=(18,16))
        self._tour_step_label=tk.Label(wrap,text='',bg=BG,fg=BLUE,font=ui.font_tuple(fonts,'ui',9,'bold'),anchor='w')
        self._tour_step_label.pack(fill='x',anchor='w')
        self._tour_title=tk.Label(wrap,text='',bg=BG,fg=TEXT,font=ui.font_tuple(fonts,'display',15,'bold'),anchor='w',justify='left',wraplength=396)
        self._tour_title.pack(fill='x',anchor='w',pady=(6,6))
        self._tour_progress=ttk.Progressbar(wrap,style='Horizontal.TProgressbar',maximum=len(steps),value=1)
        self._tour_progress.pack(fill='x',pady=(0,10))
        self._tour_body=tk.Label(wrap,text='',bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',10),anchor='w',justify='left',wraplength=396)
        self._tour_body.pack(fill='x',anchor='w')
        tk.Label(wrap,text=tr('tour_keys_hint'),bg=BG,fg=tokens['muted'],font=ui.font_tuple(fonts,'ui',9),anchor='w',justify='left',wraplength=396).pack(fill='x',anchor='w',pady=(12,0))
        nav=tk.Frame(wrap,bg=BG);nav.pack(fill='x',pady=(14,0))
        self.button(nav,tr('tour_btn_exit'),lambda:self._end_guided_tour(cancelled=True),kind='ghost',height=34).pack(side='left')
        self._tour_next_btn=self.button(nav,tr('tour_btn_next'),self._tour_next_or_done,kind='soft',height=36)
        self._tour_next_btn.pack(side='right')
        self._tour_prev_btn=self.button(nav,tr('tour_btn_prev'),lambda:self._tour_go(-1),height=36)
        self._tour_prev_btn.pack(side='right',padx=(0,8))
        self._tour_highlights=[self._make_tour_highlight() for _ in range(4)]
        self._show_tour_step(0,activate=False)
        self._tour_track_job=self.after(120,self._track_tour_position)
        w.attributes('-topmost',True);w.deiconify();w.lift();w.grab_set();w.focus_force()
        self._lock_tour_card()
        self.after(80,self._reapply_tour_card)
        self.after(260,self._reapply_tour_card)

    def _make_tour_highlight(self):
        h=tk.Toplevel(self);h.withdraw();h.overrideredirect(True);h.configure(bg=THEME['tour_highlight']);h.attributes('-topmost',True)
        return h

    def _clear_tour_highlights(self):
        self._tour_highlight_signature=None
        for h in list(getattr(self,'_tour_highlights',[]) or []):
            try:
                if h.winfo_exists():h.destroy()
            except tk.TclError:pass
        self._tour_highlights=[]

    def _position_tour_highlight(self,target):
        highlights=getattr(self,'_tour_highlights',[]) or []
        if not highlights:return
        if target is None or not target.winfo_exists():
            if getattr(self,'_tour_highlight_signature',None) is not None:
                for h in highlights:
                    try:h.withdraw()
                    except tk.TclError:pass
                self._tour_highlight_signature=None
            return
        try:
            x=target.winfo_rootx()-5;y=target.winfo_rooty()-5;w=target.winfo_width()+10;hgt=target.winfo_height()+10
        except tk.TclError:return
        signature=(int(x),int(y),int(w),int(hgt))
        if signature==getattr(self,'_tour_highlight_signature',None):
            return
        t=4
        specs=[(x,y,w,t),(x,y+hgt-t,w,t),(x,y,t,hgt),(x+w-t,y,t,hgt)]
        try:
            for h,(gx,gy,gw,gh) in zip(highlights,specs):
                h.geometry(f'{max(1,gw)}x{max(1,gh)}+{int(gx)}+{int(gy)}')
                h.deiconify();h.lift()
        except tk.TclError:return
        self._tour_highlight_signature=signature

    def _place_tour_card(self,target):
        w=getattr(self,'_tour_window',None)
        if w is None or not w.winfo_exists():return
        w.update_idletasks()
        cw=440;ch=max(180,w.winfo_reqheight());gap=14
        sx=self.winfo_rootx();sy=self.winfo_rooty();sw=self.winfo_width();sh=self.winfo_height()
        if target is not None and target.winfo_exists():
            tx,ty=target.winfo_rootx(),target.winfo_rooty();tw,th=target.winfo_width(),target.winfo_height()
        else:
            tx,ty,tw,th=sx,sy,sw,sh
        right_space=self.winfo_screenwidth()-(sx+sw)
        if right_space>=cw+24:
            x=sx+sw+gap;y=max(sy+8,min(ty,sy+sh-ch-8))
        elif ty+th+gap+ch<=sy+sh-8:
            x=tx+(tw-cw)//2;y=ty+th+gap
            x=max(sx+8,min(x,sx+sw-cw-8));y=max(sy+8,min(y,sy+sh-ch-8))
        elif ty-gap-ch>=sy+8:
            x=tx+(tw-cw)//2;y=ty-gap-ch
            x=max(sx+8,min(x,sx+sw-cw-8));y=max(sy+8,min(y,sy+sh-ch-8))
        else:
            x=sx+sw-cw-14;y=sy+sh-ch-14
            x=max(sx+8,min(x,sx+sw-cw-8));y=max(sy+8,min(y,sy+sh-ch-8))
        self._tour_geometry=f'{cw}x{ch}+{int(x)}+{int(y)}'
        w.geometry(self._tour_geometry)

    def _track_tour_position(self):
        self._tour_track_job=None
        w=getattr(self,'_tour_window',None)
        if w is None or not w.winfo_exists():return
        steps=getattr(self,'_tour_steps_list',[]) or []
        if steps:
            step=steps[min(max(self._tour_index,0),len(steps)-1)]
            self._position_tour_highlight(self._tour_target_widget(step.get('target')))
        self._lock_tour_card()
        self._tour_track_job=self.after(120,self._track_tour_position)

    def _reapply_tour_card(self):
        w=getattr(self,'_tour_window',None);steps=getattr(self,'_tour_steps_list',[]) or []
        if w is None or not w.winfo_exists() or not steps:return
        step=steps[min(max(self._tour_index,0),len(steps)-1)]
        self._place_tour_card(self._tour_target_widget(step.get('target')))
        self._lock_tour_card()

    def _lock_tour_card(self,focus=False):
        """Reaplica posição, topo e bloqueio do cartão do tour; impede que ele seja arrastado."""
        w=getattr(self,'_tour_window',None);target=getattr(self,'_tour_geometry',None)
        if w is None or not target:return
        try:
            if not w.winfo_exists():return
            if w.geometry()!=target:w.geometry(target)
            w.attributes('-topmost',True)
            try:w.lift()
            except tk.TclError:pass
            self._force_locked_window_position(w,target)
            try:w.grab_set()
            except tk.TclError:pass
            if focus:
                try:w.focus_force()
                except tk.TclError:pass
        except tk.TclError:pass

    def _on_tour_configure(self,event=None):
        """Se o usuário tentar arrastar/redimensionar o tour, reaplica o quadro travado."""
        w=getattr(self,'_tour_window',None);target=getattr(self,'_tour_geometry',None)
        if w is None or target is None or event is None or event.widget is not w:return
        try:
            if not w.winfo_exists() or w.geometry()==target:return
        except tk.TclError:return
        if getattr(self,'_tour_lock_after',None):return
        self._tour_lock_after=self.after(15,self._apply_tour_lock)

    def _apply_tour_lock(self):
        self._tour_lock_after=None
        self._lock_tour_card()

    def _show_tour_step(self,index,activate=True):
        w=getattr(self,'_tour_window',None);steps=getattr(self,'_tour_steps_list',[]) or []
        if w is None or not w.winfo_exists() or not steps:return
        index=max(0,min(index,len(steps)-1));self._tour_index=index;step=steps[index]
        self._tour_step_label.configure(text=tr('tour_step',current=index+1,total=len(steps)))
        self._tour_title.configure(text=step['title'])
        self._tour_body.configure(text=step['body'])
        self._tour_progress.configure(maximum=len(steps),value=index+1)
        self._tour_prev_btn.configure(state='normal' if index>0 else 'disabled')
        self._tour_next_btn.configure(text=tr('tour_btn_done') if index==len(steps)-1 else tr('tour_btn_next'))
        target=self._tour_target_widget(step.get('target'))
        self._position_tour_highlight(target)
        self._place_tour_card(target)
        w.lift()
        if activate:
            self.after(60,self._reapply_tour_card)
            self.after(220,self._reapply_tour_card)
            try:w.focus_force()
            except tk.TclError:pass

    def _tour_go(self,delta):
        w=getattr(self,'_tour_window',None);steps=getattr(self,'_tour_steps_list',[]) or []
        if w is None or not w.winfo_exists() or not steps:return
        new=self._tour_index+delta
        if new<0:return
        if new>=len(steps):
            self._end_guided_tour(cancelled=False);return
        self._show_tour_step(new)

    def _tour_next_or_done(self):
        steps=getattr(self,'_tour_steps_list',[]) or []
        if not steps:return
        if self._tour_index>=len(steps)-1:
            self._end_guided_tour(cancelled=False)
        else:
            self._tour_go(1)

    def _end_guided_tour(self,cancelled=False):
        w=getattr(self,'_tour_window',None)
        self._tour_window=None
        for attr in ('_tour_track_job','_tour_lock_after'):
            job=getattr(self,attr,None)
            if job:
                try:self.after_cancel(job)
                except tk.TclError:pass
            setattr(self,attr,None)
        self._tour_geometry=None
        self._clear_tour_highlights()
        self._release_main_lock()
        if w is not None:
            try:
                if w.winfo_exists():
                    try:w.grab_release()
                    except tk.TclError:pass
                    w.destroy()
            except tk.TclError:pass
        self._tour_steps_list=[];self._tour_index=0
        self._set_status(tr('tour_closed') if cancelled else tr('tour_finished'))


    def edit_index(self,n):
        if self.busy:return
        self.focus_item(n)
        self.edit()
    def _legacy_edit_120(self):
        if self.busy:return
        item=self.selected()
        if item is None:return
        tokens=THEME;fonts=self.fonts
        w=tk.Toplevel(self);w.title(tr('msg_edit_window',name=item['name']));w.geometry('920x760');w.minsize(760,550);w.configure(bg=BG);w.transient(self);w.grab_set()
        self._style_dialog(w)
        header=tk.Frame(w,bg=BG);header.pack(fill='x',padx=24,pady=(20,8))
        tk.Label(header,text=tr('msg_edit_title'),bg=BG,fg=TEXT,font=ui.font_tuple(fonts,'display',19,'bold')).pack(anchor='w')
        tk.Label(header,text=tr('edit_subtitle'),bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',10)).pack(anchor='w',pady=(3,0))
        outer=tk.Frame(w,bg=BG);outer.pack(fill='both',expand=True,padx=18,pady=(6,0))
        canvas=tk.Canvas(outer,bg=BG,highlightthickness=0)
        scroll=ttk.Scrollbar(outer,command=canvas.yview)
        canvas.configure(yscrollcommand=scroll.set)
        scroll.pack(side='right',fill='y');canvas.pack(side='left',fill='both',expand=True)
        body=tk.Frame(canvas,bg=BG);body.columnconfigure(1,weight=1)
        window=canvas.create_window((0,0),window=body,anchor='nw')
        body.bind('<Configure>',lambda e:canvas.configure(scrollregion=canvas.bbox('all')))
        canvas.bind('<Configure>',lambda e:canvas.itemconfigure(window,width=e.width))
        def wheel(e):canvas.yview_scroll(-int(e.delta/120),'units');return 'break'
        w.bind('<MouseWheel>',wheel)
        keys=['name','description','source','action','dest','inner','args','portable','icon']
        v={k:tk.StringVar(value=item.get(k,'')) for k in keys}
        def field(label,key,row):
            ttk.Label(body,text=label,font=ui.font_tuple(fonts,'ui',10)).grid(row=row,column=0,padx=(14,12),pady=9,sticky='w')
            entry=ttk.Combobox(body,textvariable=v[key],values=ACTIONS,state='readonly') if key=='action' else ttk.Entry(body,textvariable=v[key])
            entry.grid(row=row,column=1,padx=(0,8),pady=5,sticky='ew');return entry
        for row,(label,key) in enumerate([(tr('field_name'),'name'),(tr('field_description'),'description'),(tr('field_source'),'source'),(tr('field_action'),'action'),(tr('field_dest'),'dest'),(tr('field_inner'),'inner'),(tr('field_args'),'args'),(tr('field_portable'),'portable'),(tr('field_icon'),'icon')]):field(label,key,row)
        def source_pick():
            p=filedialog.askopenfilename(parent=w)
            if p:v['source'].set(p)
        self.button(body,tr('btn_choose'),source_pick,height=34).grid(row=2,column=2,padx=(0,10))
        def folder_pick():
            p=filedialog.askdirectory(parent=w)
            if p:v['dest'].set(p)
        self.button(body,tr('btn_choose'),folder_pick,height=34).grid(row=4,column=2,padx=(0,10))
        def exe_pick():
            p=filedialog.askopenfilename(parent=w,initialdir=v['dest'].get(),filetypes=[('Executável','*.exe')])
            if not p:return
            try:v['portable'].set(str(Path(p).resolve().relative_to(Path(v['dest'].get()).resolve())))
            except ValueError:messagebox.showerror('Portable',tr('msg_portable_error'),parent=w)
        self.button(body,tr('btn_choose_exe'),exe_pick,height=34).grid(row=7,column=2,padx=(0,10))
        def icon_pick():
            if Image is None:return messagebox.showinfo('Imagens',tr('msg_pillow_info'),parent=w)
            p=filedialog.askopenfilename(parent=w,filetypes=[('Imagens','*.png *.jpg *.jpeg')])
            if p:v['icon'].set(p)
        iconbar=tk.Frame(body,bg=BG);iconbar.grid(row=8,column=2,padx=(0,8),sticky='w')
        self.button(iconbar,tr('btn_choose'),icon_pick,height=34).pack(side='left');self.button(iconbar,tr('btn_clear'),lambda:v['icon'].set(''),height=34,kind='ghost').pack(side='left',padx=4)
        password=tk.StringVar(value=item.get('password',''))
        ttk.Label(body,text=tr('field_password'),font=ui.font_tuple(fonts,'ui',10)).grid(row=9,column=0,padx=(14,12),pady=9,sticky='w')
        passwordentry=ttk.Entry(body,textvariable=password,show='*');passwordentry.grid(row=9,column=1,padx=(0,8),sticky='ew')
        show=tk.BooleanVar(value=False)
        ui.RoundCheck(body,show,command=lambda:passwordentry.configure(show='' if show.get() else '*'),tokens=tokens,font=ui.font_tuple(fonts,'ui',10),text=tr('field_show_password'),bg=BG,size=18).grid(row=9,column=2,padx=(4,10),sticky='w')
        silent=tk.BooleanVar(value=item.get('silent',False));desktop=tk.BooleanVar(value=item.get('desktop',False));startmenu=tk.BooleanVar(value=item.get('startmenu',False))
        for row,text,var in [(10,tr('field_silent'),silent),(11,tr('field_desktop'),desktop),(12,tr('field_startmenu'),startmenu)]:
            ui.RoundCheck(body,var,tokens=tokens,font=ui.font_tuple(fonts,'ui',10),text=text,bg=BG,size=19).grid(row=row,column=0,columnspan=3,padx=(14,12),pady=6,sticky='w')
        hint=tk.Frame(body,bg=tokens['surface'],highlightthickness=1,highlightbackground=BORDER)
        hint.grid(row=13,column=0,columnspan=3,padx=(14,16),pady=(16,14),sticky='ew')
        tk.Frame(hint,bg=BLUE,width=3).pack(side='left',fill='y')
        tk.Label(hint,text=tr('field_hint'),bg=tokens['surface'],fg=MUTED,font=ui.font_tuple(fonts,'ui',9),justify='left',anchor='w',wraplength=720,padx=14,pady=10).pack(side='left',fill='x',expand=True)
        def accept():
            data={k:x.get().strip() for k,x in v.items()}
            try:
                if not data['name'] or not Path(data['source']).is_file():raise ValueError(tr('msg_edit_invalid'))
                if Path(data['source']).suffix.lower() not in ARCHIVES+('.exe','.msi'):raise ValueError(tr('msg_edit_format'))
                if data['action'] not in ACTIONS:raise ValueError(tr('msg_edit_action'))
                if data['action']!='Instalar' and not data['dest']:raise ValueError(tr('msg_edit_dest_required'))
                if data['action']=='Extrair e instalar':internal(data['dest'],data['inner'])
                if desktop.get() or startmenu.get():
                    if data['action']=='Instalar':raise ValueError(tr('msg_edit_shortcut_install'))
                    if internal(data['dest'],data['portable']).suffix.lower()!='.exe':raise ValueError(tr('msg_edit_portable_exe'))
                if data['icon'] and data['icon']!=item.get('icon',''):
                    if Image is None:raise ValueError(tr('msg_edit_pillow'))
                    with Image.open(data['icon']) as im:
                        if im.format not in ('PNG','JPEG'):raise ValueError(tr('msg_edit_image_format'))
                        normalized=ImageOps.exif_transpose(im).convert('RGBA');normalized.thumbnail((256,256),Image.Resampling.LANCZOS)
                        owned=ICONS/(uuid.uuid4().hex+'.png');normalized.save(owned)
                    data['icon']=str(owned)
                data['password']=password.get();item.update(data,silent=silent.get(),desktop=desktop.get(),startmenu=startmenu.get(),status=tr('status_ready_short'))
                self.save();self.refresh()
                self._set_status(tr('msg_item_saved',name=self._short_name(data['name'])))
                w.destroy()
            except Exception as exc:messagebox.showerror(tr('msg_edit_title_error'),str(exc),parent=w)
        footer=tk.Frame(w,bg=BG);footer.pack(side='bottom',fill='x',padx=24,pady=(10,18))
        self.button(footer,tr('btn_cancel'),w.destroy).pack(side='left');self.button(footer,tr('btn_save'),accept,primary=True,height=38).pack(side='right')

    def start(self):
        if self.busy:return
        jobs=[(n,dict(i)) for n,i in enumerate(self.items) if i.get('selected')]
        if not jobs:return messagebox.showinfo(tr('msg_no_selection_title'),tr('msg_no_selection'))
        if any(item.get('password') or item.get('password_enc') for _,item in jobs):
            if not self._ensure_vault_unlocked():return
            jobs=[(n,dict(self.items[n])) for n,_ in jobs]
        errors,warnings=services.preflight_jobs(jobs,tr)
        if errors:
            messagebox.showwarning(tr('preflight_title'),tr('preflight_errors_header')+'\n\n'+'\n'.join('•  '+error for error in errors))
            self._set_status(tr('preflight_blocked_status'));return
        summary=[]
        for _n,item in jobs:
            line=item['name']+': '+action_label(item.get('action',''))
            if item.get('action')!='Instalar' and item.get('dest'):line+='  →  '+str(item['dest'])
            summary.append(line)
        prompt='\n'.join(summary)+'\n\n'+tr('msg_confirm_run')
        title=tr('msg_confirm_run_title')
        if warnings:
            prompt=tr('preflight_warnings_header')+'\n'+'\n'.join('•  '+warning for warning in warnings)+'\n\n'+prompt
            title=tr('preflight_title')
        if not messagebox.askyesno(title,prompt):return
        self.busy=True;self.stop.clear();self.progress['maximum']=len(jobs);self.progress['value']=0
        self.progress_count.set(tr('progress_count',done=0,total=len(jobs)))
        self._run_id=uuid.uuid4().hex;self._run_failed_keys=set()
        for b in self.controls+[self.run,self.allcheck]:b.configure(state='disabled')
        self.cancel.configure(state='normal')
        self._status_action=None
        self._refresh_status_buttons()
        self.refresh();threading.Thread(target=self.worker,args=(jobs,),daemon=True).start()
    def emit(self,text):self.events.put(('log',text))
    def _fit_readable_window(self):
        self.update_idletasks()
        sw=self.winfo_screenwidth();sh=self.winfo_screenheight()
        width=min(self._px(1160),max(480,sw-48))
        height=min(self._px(920),max(400,sh-96))
        self.minsize(min(self._px(760),width),min(self._px(520),height))
        self.geometry(f'{width}x{height}')
        self.log.configure(height=4)
        actual=self._scale_detected
        if actual is None:self.emit(tr('log_scale_none'))
        else:self.emit(tr('log_scale_info',actual=actual,max=min(actual,250)))
    def _queue_layout(self,event):
        if event.widget!=self:return
        if getattr(self,'_layout_job',None):self.after_cancel(self._layout_job)
        self._layout_job=self.after(180,self._layout_toolbar)
    def _layout_toolbar(self):
        self._layout_job=None
        toolbar=getattr(self,'_toolbar',None)
        if toolbar is None:return
        buttons=[w for w in toolbar.winfo_children() if isinstance(w,(tk.Button,ui.PillButton))]
        if not buttons:return
        available=max(260,self.winfo_width()-64)
        signature=(available,tuple(w.winfo_reqwidth() for w in buttons))
        if signature==getattr(self,'_toolbar_signature',None):return
        self._toolbar_signature=signature
        for b in buttons:
            if b.winfo_manager()=='pack':b.pack_forget()
        row=0;column=0;used=0
        for b in buttons:
            width=b.winfo_reqwidth()+8
            if used and used+width>available:row+=1;column=0;used=0
            b.grid(row=row,column=column,padx=(0,8),pady=(0,6),sticky='w')
            used+=width;column+=1
    def _read_msi_text(self,path):
        if path is None:return ''
        try:
            raw=Path(path).read_bytes()
            if raw.startswith((b'\xff\xfe',b'\xfe\xff')):return raw.decode('utf-16',errors='replace')
            if raw[:200].count(b'\x00')>10:return raw.decode('utf-16-le',errors='replace')
            try:return raw.decode('utf-8-sig')
            except UnicodeDecodeError:return raw.decode('cp1252',errors='replace')
        except OSError:return ''
    def _msi_reason(self,result,text):
        import re
        if result==1603 and re.search(r'a newer version of [^\r\n]+ is already installed',text,re.I):
            return 'Instalação bloqueada: o MSI detectou uma versão mais nova. A versão solicitada não foi instalada.' if CURRENT_LANG=='pt' else 'Installation blocked: the MSI detected a newer version. The requested version was not installed.'
        messages={
            1602:'Instalação cancelada.' if CURRENT_LANG=='pt' else 'Installation canceled.',
            1618:'Há outra instalação em andamento. Aguarde e tente novamente.' if CURRENT_LANG=='pt' else 'Another installation is in progress. Wait and try again.',
            1619:'O Windows Installer não conseguiu abrir o pacote. Confira o arquivo e as permissões.' if CURRENT_LANG=='pt' else 'Windows Installer could not open the package. Check the file and permissions.',
            1638:'Outra versão deste produto já está instalada. Consulte o log para verificar a incompatibilidade.' if CURRENT_LANG=='pt' else 'Another version of this product is already installed. Check the log for incompatibility.'
        }
        return messages.get(result,f'Instalação falhou (código {result}). O código sozinho não determina a causa; consulte o log detalhado.' if CURRENT_LANG=='pt' else f'Installation failed (code {result}). The code alone does not determine the cause; check the detailed log.')
    def _watch_installer(self,command,cwd,msi_log=None):
        import time,re
        started=time.monotonic();last_notice=started;last_scan=0;last_action=''
        process=spawn_process(command,cwd=str(cwd),shell=False)
        stages={'CostInitialize':'Calculando requisitos' if CURRENT_LANG=='pt' else 'Calculating requirements','CostFinalize':'Verificando espaço e destinos' if CURRENT_LANG=='pt' else 'Checking space and destinations','InstallValidate':'Validando instalação' if CURRENT_LANG=='pt' else 'Validating installation','InstallFiles':'Copiando arquivos' if CURRENT_LANG=='pt' else 'Copying files','WriteRegistryValues':'Gravando configurações' if CURRENT_LANG=='pt' else 'Writing settings','CreateShortcuts':'Criando atalhos' if CURRENT_LANG=='pt' else 'Creating shortcuts','InstallFinalize':'Finalizando instalação' if CURRENT_LANG=='pt' else 'Finalizing installation','LaunchConditions':'Verificando condições de instalação' if CURRENT_LANG=='pt' else 'Checking install conditions','FindRelatedProducts':'Verificando versões existentes' if CURRENT_LANG=='pt' else 'Checking existing versions'}
        while process.poll() is None:
            now=time.monotonic()
            if msi_log is not None and now-last_scan>=2:
                last_scan=now;text=self._read_msi_text(msi_log)
                actions=re.findall(r'Action start [^\r\n]*?: ([A-Za-z_][A-Za-z_0-9.]*)\.',text)
                if actions and actions[-1]!=last_action:
                    last_action=actions[-1]
                    if last_action in stages:self.emit(tr('install_msi_stage',stage=stages[last_action]))
            if now-last_notice>=8:
                seconds=int(now-started)
                self.emit(tr('install_waiting',s=seconds))
                last_notice=now
            time.sleep(0.35)
        elapsed=time.monotonic()-started
        self.emit(tr('install_finished',s=elapsed,code=process.returncode))
        return process.returncode
    def install(self,p,item):
        if not p.is_file():raise ValueError('Instalador não encontrado: '+str(p))
        ext=p.suffix.lower();extra=item.get('args','');msi_log=None
        if ext=='.msi':
            exe=Path(os.environ.get('SystemRoot','C:/Windows'))/'System32/msiexec.exe'
            msi_log=LOGS/('msi-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')+'.log')
            args='/i '+subprocess.list2cmdline([str(p)])+' /norestart /L*v '+subprocess.list2cmdline([str(msi_log)])
            args+=' /quiet' if item.get('silent') else ' /passive';args+=' '+extra
            self.emit(tr('install_msi_silent') if item.get('silent') else tr('install_msi_passive'))
            self.emit(tr('install_msi_log',path=str(msi_log)))
        elif ext=='.exe':
            exe=p;args=extra
            self.emit(tr('install_exe_args') if extra else tr('install_exe_noargs'))
        else:raise ValueError('Instalador precisa ser .exe ou .msi.')
        command=subprocess.list2cmdline([str(exe)])+' '+args
        result=self._watch_installer(command,p.parent,msi_log)
        self._last_exit_code=result
        if result==0:return tr('install_msi_done') if ext=='.msi' else tr('install_exe_done')
        if ext=='.msi':
            if result==3010:return tr('install_msi_reboot_pending')
            if result==1641:self.stop.set();return tr('install_msi_reboot_started')
            raise RuntimeError(self._msi_reason(result,self._read_msi_text(msi_log))+' Log: '+str(msi_log))
        raise RuntimeError(f'EXE retornou {result}. A interpretação depende do fabricante; instalação não confirmada.')
    def worker(self,jobs):
        try:
            for pos,(n,item) in enumerate(jobs,1):
                if self.stop.is_set():break
                started=time.monotonic();self._last_exit_code=None;state=''
                self.events.put(('status',n,tr('status_processing')));self.emit(tr('install_starting',name=item['name']))
                try:
                    p=Path(item['source']).resolve();action=item['action']
                    if not p.is_file():raise ValueError('Arquivo de origem não encontrado.')
                    if action not in ACTIONS:raise ValueError('Ação inválida.')
                    if action=='Instalar':state=self.install(p,item)
                    else:
                        if p.suffix.lower() not in ARCHIVES:raise ValueError('Esta ação exige um compactado suportado.')
                        z=find7z();dest=Path(item['dest']).resolve()
                        if action=='Extrair e instalar':
                            installer=internal(dest,item.get('inner',''))
                            if installer.exists():raise ValueError('Instalador interno já existe. Use destino novo para evitar executar arquivo antigo.')
                        dest.mkdir(parents=True,exist_ok=True)
                        password=item.get('password') or '__SEM_SENHA_CONFIGURADA__'
                        command=[z,'x',str(p),'-o'+str(dest),'-aos','-y','-spd','-p'+password]
                        with self.logfile.open('a',encoding='utf-8') as log:
                            log.write('\n--- Saída do 7-Zip (comando/senha não registrados) ---\n');log.flush()
                            result=run_process(command,stdout=log,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,creationflags=subprocess.CREATE_NO_WINDOW).returncode
                        self._last_exit_code=result
                        if result!=0:raise RuntimeError(tr('extract_error',code=result))
                        self.emit(tr('extract_done',path=str(dest)))
                        state=self.install(internal(dest,item['inner']),item) if action=='Extrair e instalar' else 'Extração concluída'
                        if item.get('desktop') or item.get('startmenu'):
                            try:create_shortcuts(item);self.emit(tr('shortcuts_created',name=item['name']))
                            except Exception as exc:state+='; atalho falhou';self.emit(tr('shortcut_failed',exc=str(exc)))
                    self.events.put(('status',n,state));self.emit(item['name']+': '+state)
                    status='warning' if 'atalho falhou' in state else 'success';message=state
                except Exception as exc:
                    status='error';message=str(exc) or tr('status_error')
                    self.events.put(('status',n,tr('status_error')));self.emit(item['name']+': '+tr('error_prefix',exc=str(exc)))
                self.events.put(('item_done',n,status,message,time.monotonic()-started,getattr(self,'_last_exit_code',None)))
                self.events.put(('progress',pos))
        finally:self.events.put(('done',))
    def poll(self):
        try:
            while True:
                e=self.events.get_nowait()
                if e[0]=='log':
                    text=datetime.datetime.now().strftime('[%H:%M:%S] ')+e[1]+'\n'
                    with self.logfile.open('a',encoding='utf-8') as f:f.write(text)
                    self._log_lines.append(text)
                    self.log.configure(state='normal');self.log.insert('end',text);self.log.see('end');self.log.configure(state='disabled')
                elif e[0]=='status':self.items[e[1]]['status']=e[2];self.refresh();self.info.set(self.items[e[1]]['name']+': '+e[2])
                elif e[0]=='item_done':
                    _,idx,status,message,duration,exit_code=e
                    item=self.items[idx] if 0<=idx<len(self.items) else {}
                    record={
                        'id':uuid.uuid4().hex,'run_id':self._run_id or '',
                        'timestamp':datetime.datetime.now().isoformat(timespec='seconds'),
                        'name':item.get('name',''),'action':item.get('action',''),
                        'source':item.get('source',''),'dest':item.get('dest',''),
                        'profile':item.get('profile_name',''),'status':status,'message':message,
                        'duration':round(float(duration or 0),2),'exit_code':exit_code,'logfile':str(self.logfile),
                    }
                    history=load_history();history.append(record);save_history(history)
                    if status=='error' and self._run_id:
                        self._run_failed_keys.add((str(item.get('name','')),str(item.get('source',''))))
                elif e[0]=='progress':
                    self.progress['value']=e[1]
                    self.progress_count.set(tr('progress_count',done=e[1],total=int(self.progress['maximum'])))
                elif e[0]=='done':
                    self.busy=False;self.save()
                    for b in self.controls+[self.run,self.allcheck]:b.configure(state='normal')
                    self.cancel.configure(state='disabled');self._refresh_status_buttons()
                    self.refresh()
                    failures=len(self._run_failed_keys)
                    if failures:
                        self._set_status(tr('queue_finished_with_failures',count=failures),action_text=tr('btn_retry_failures'),action_command=lambda:self.retry_failed())
                    else:self._set_status(tr('queue_finished'))
        except queue.Empty:pass
        self.after(100,self.poll)
    # ---------- helpers para os novos diálogos da 1.3.0 ----------
    def _new_toplevel(self,title,resizable=(False,True)):
        w=tk.Toplevel(self);w.title(title);w.configure(bg=BG);w.resizable(*resizable);w.transient(self);w.grab_set();self._style_dialog(w)
        return w

    def _prompt_text(self,title,prompt,initial=''):
        w=tk.Toplevel(self);w.title(title);w.configure(bg=BG);w.resizable(False,False);w.transient(self);w.grab_set();self._style_dialog(w)
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=22,pady=18)
        tk.Label(wrap,text=prompt,bg=BG,fg=TEXT,font=ui.font_tuple(self.fonts,'ui',10)).pack(anchor='w')
        var=tk.StringVar(value=initial)
        entry=ttk.Entry(wrap,textvariable=var,width=46);entry.pack(fill='x',pady=(8,14));entry.focus_set();entry.select_range(0,'end')
        result={'value':None}
        def ok(event=None):
            value=var.get().strip()
            if not value:
                messagebox.showwarning(title,tr('prompt_value_required'),parent=w);return 'break'
            result['value']=value;w.destroy();return 'break'
        footer=tk.Frame(wrap,bg=BG);footer.pack(fill='x')
        self.button(footer,tr('btn_cancel'),w.destroy).pack(side='left')
        self.button(footer,tr('btn_save'),ok,primary=True,height=38).pack(side='right')
        w.bind('<Return>',ok);w.bind('<Escape>',lambda e:w.destroy())
        self._center_dialog(w,min_width=420)
        self.wait_window(w)
        return result['value']

    def _tree_widget(self,parent,columns,headings,widths,height=10):
        frame=tk.Frame(parent,bg=BG)
        tree=ttk.Treeview(frame,columns=columns,show='headings',height=height,selectmode='browse')
        for col,heading,width in zip(columns,headings,widths):
            tree.heading(col,text=heading,anchor='w');tree.column(col,width=self._px(width),minwidth=self._px(40),anchor='w',stretch=col in ('name','item','title','note','message','args','file'))
        sb=ttk.Scrollbar(frame,orient='vertical',command=tree.yview);tree.configure(yscrollcommand=sb.set)
        tree.pack(side='left',fill='both',expand=True);sb.pack(side='right',fill='y')
        return frame,tree

    # ---------- perfis: identificação, biblioteca e gerenciador ----------
    def _custom_profile_updates(self):
        try:
            if not USER_PROFILES_FILE.exists():return []
            data=json.loads(USER_PROFILES_FILE.read_text(encoding='utf-8'))
            return [p for p in data if isinstance(p,dict)] if isinstance(data,list) else []
        except (OSError,ValueError,TypeError,AttributeError):
            return []

    def _write_custom_profiles(self,updates):
        USER_PROFILES_FILE.parent.mkdir(parents=True,exist_ok=True)
        write_json(USER_PROFILES_FILE,updates)

    def _load_profiles_safe(self,parent=None):
        try:return perfis.load_profiles()
        except Exception as exc:
            messagebox.showerror(tr('profile_library_error_title'),str(exc),parent=parent or self);return None

    def _profile_reason(self,e):
        try:return int(e.get('score',0))
        except (TypeError,ValueError):return 0

    def _choose_profile_dialog(self,pairs,parent=None):
        w=tk.Toplevel(self);w.title(tr('profile_ambiguous_title'));w.configure(bg=BG);w.resizable(False,False);w.transient(self);w.grab_set();self._style_dialog(w)
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=22,pady=20)
        tk.Label(wrap,text=tr('profile_ambiguous_body'),bg=BG,fg=TEXT,font=ui.font_tuple(self.fonts,'ui',10),justify='left',anchor='w',wraplength=520).pack(anchor='w')
        choices=[tr('profile_manual_choice')]+[p['name'] for p,_e in pairs]
        var=tk.StringVar(value=choices[0])
        ttk.Combobox(wrap,textvariable=var,values=choices,state='readonly',width=58).pack(fill='x',pady=(12,14))
        result={'pair':None}
        def done():
            choice=var.get()
            if choice in choices[1:]:result['pair']=pairs[choices.index(choice)-1]
            w.destroy()
        footer=tk.Frame(wrap,bg=BG);footer.pack(fill='x')
        self.button(footer,tr('btn_cancel'),w.destroy).pack(side='left')
        self.button(footer,tr('profile_btn_continue'),done,primary=True,height=38).pack(side='right')
        w.bind('<Escape>',lambda e:w.destroy())
        self._center_dialog(w,min_width=520)
        self.wait_window(w)
        return result['pair']

    def _profile_suggestion(self,item,parent=None):
        source=str(item.get('source',''))
        if not source or not Path(source).is_file():
            messagebox.showwarning(tr('profile_library_error_title'),tr('preflight_error_source_missing',name=item.get('name','?'),source=source or '—'),parent=parent or self)
            return 'manual'
        profiles=self._load_profiles_safe(parent)
        if profiles is None:return 'manual'
        try:
            self.configure(cursor='watch');self.update_idletasks()
            try:m=perfis.metadata(source)
            finally:self.configure(cursor='')
        except Exception as exc:
            messagebox.showerror(tr('profile_library_error_title'),str(exc),parent=parent or self);return 'manual'
        found=perfis.candidates(profiles,source,m)
        if not found:
            item['profile_note']=tr('profile_manual_note');return 'manual'
        ambiguous=len(found)>1
        chosen=found[0] if not ambiguous else self._choose_profile_dialog(found,parent)
        if chosen is None:
            item['profile_note']=tr('profile_manual_note');return 'manual'
        p,e=chosen
        item['profile_id']=p['id'];item['profile_name']=p['name'];item['profile_source']=p['source']
        item['profile_evidence']={**e,'signature_status':m.get('signature'),'signer':m.get('signer'),'product':m.get('product'),'company':m.get('company')}
        item['profile_note']=p.get('note','')
        if p.get('arguments') is None:
            messagebox.showinfo(tr('profile_without_args_title'),tr('profile_without_args_body',name=p['name'],note=p.get('note','')),parent=parent or self)
            item['profile_note']=tr('profile_manual_note');return 'manual'
        status=m.get('signature') or tr('profile_unavailable');signer=m.get('signer') or tr('profile_no_signer')
        details='\n'.join([
            tr('profile_detail_profile')+': '+p['name'],
            tr('profile_detail_file')+': '+Path(source).name,
            tr('profile_detail_args')+': '+str(p.get('arguments') or ''),
            '',
            tr('profile_detail_name')+': '+tr('profile_value_match' if e.get('filename') else 'profile_value_unconfirmed'),
            tr('profile_detail_metadata')+': '+tr('profile_value_match' if e.get('metadata') else 'profile_value_unconfirmed'),
            tr('profile_detail_signature')+': '+str(status)+' — '+str(signer),
        ])
        if e.get('conflicts'):
            details+='\n\n'+tr('profile_conflicts_header')+'\n'+'\n'.join(e['conflicts'])
        verified=e.get('score')==3 and not e.get('conflicts') and not ambiguous
        if not verified:
            decision=messagebox.askyesnocancel(tr('profile_confirm_title'),details+'\n\n'+tr('profile_unverified_note'),parent=parent or self)
            if decision is None:return 'cancel'
            if not decision:
                item['profile_note']=tr('profile_manual_note');return 'manual'
        item['args']=p.get('arguments','');item['profile_applied']=True
        item['profile_note']=tr('profile_verified_note' if verified else 'profile_accepted_note',note=p.get('note',''))
        return 'applied'

    def _detect_batch_profile(self,item):
        source=str(item.get('source',''))
        profiles=perfis.load_profiles()
        m=perfis.metadata(source)
        found=perfis.candidates(profiles,source,m)
        if len(found)==1 and found[0][0].get('arguments'):
            p,e=found[0]
            return {'profile':p,'evidence':e,'metadata':m,'verified':e.get('score')==3 and not e.get('conflicts')}
        return None

    def _apply_batch_profile(self,item,hit):
        p=hit['profile'];e=hit['evidence'];m=hit['metadata']
        item['profile_id']=p['id'];item['profile_name']=p['name'];item['profile_source']=p['source']
        item['profile_evidence']={**e,'signature_status':m.get('signature'),'signer':m.get('signer'),'product':m.get('product'),'company':m.get('company')}
        item['profile_note']=tr('profile_batch_note',note=p.get('note',''))
        item['args']=p.get('arguments','');item['profile_applied']=True

    def _profile_editor_dialog(self,profile,title,existing_ids=None,original_id=None):
        fields=[('profiles_field_id','id'),('profiles_field_name','name'),('profiles_field_filename_regex','filename_regex'),('profiles_field_product_regex','product_regex'),('profiles_field_publisher_regex','publisher_regex'),('profiles_field_arguments','arguments'),('profiles_field_source','source'),('profiles_field_note','note')]
        existing_ids=set(existing_ids or [])
        w=tk.Toplevel(self);w.title(title);w.configure(bg=BG);w.resizable(False,False);w.transient(self);w.grab_set();self._style_dialog(w)
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=22,pady=(18,0));wrap.columnconfigure(1,weight=1)
        vars={}
        for row,(label_key,key) in enumerate(fields):
            tk.Label(wrap,text=tr(label_key),bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',10)).grid(row=row,column=0,sticky='w',padx=(0,12),pady=6)
            var=tk.StringVar(value=str(profile.get(key) or ''));vars[key]=var
            ttk.Entry(wrap,textvariable=var,width=58).grid(row=row,column=1,sticky='ew',pady=6)
        tk.Label(wrap,text=tr('field_hint'),bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',8),justify='left',anchor='w',wraplength=680).grid(row=len(fields),column=0,columnspan=2,sticky='w',pady=(8,0))
        result={'profile':None}
        def save():
            data={k:(v.get().strip() if k!='arguments' else v.get()) for k,v in vars.items()}
            try:
                if not __import__('re').fullmatch(r'[a-z0-9][a-z0-9-]*',data['id']):raise ValueError(tr('profiles_invalid_id'))
                if data['id'] in existing_ids and data['id']!=original_id:raise ValueError(tr('profiles_invalid_id'))
                if not data['name'] or not data['source'] or not data['filename_regex']:raise ValueError(tr('profiles_invalid_fields'))
                for key in ('filename_regex','product_regex','publisher_regex'):
                    try:__import__('re').compile(data[key],__import__('re').I)
                    except __import__('re').error as exc:
                        field_key={'filename_regex':'profiles_field_filename_regex','product_regex':'profiles_field_product_regex','publisher_regex':'profiles_field_publisher_regex'}[key]
                        raise ValueError(tr('profiles_invalid_regex',field=tr(field_key),exc=str(exc)))
                updated={
                    'id':data['id'],'name':data['name'],'filename_regex':data['filename_regex'],
                    'product_regex':data['product_regex'],'publisher_regex':data['publisher_regex'],
                    'arguments':data['arguments'].strip() or None,'source':data['source'],'note':data['note'],
                }
                result['profile']=updated;w.destroy()
            except Exception as exc:messagebox.showerror(title,str(exc),parent=w)
        footer=tk.Frame(w,bg=BG);footer.pack(fill='x',padx=22,pady=(14,18))
        self.button(footer,tr('btn_cancel'),w.destroy).pack(side='left')
        self.button(footer,tr('btn_save'),save,primary=True,height=38).pack(side='right')
        w.bind('<Escape>',lambda e:w.destroy());w.bind('<Return>',lambda e:save())
        self._center_dialog(w,min_width=700)
        self.wait_window(w)
        return result['profile']

    def open_profiles_manager(self):
        if self.busy:return
        profiles=self._load_profiles_safe()
        if profiles is None:return
        w=tk.Toplevel(self);w.title(tr('profiles_window_title'));w.configure(bg=BG);w.transient(self);w.grab_set();self._style_dialog(w)
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=24,pady=(20,0))
        tk.Label(wrap,text=tr('profiles_window_title'),bg=BG,fg=TEXT,font=ui.font_tuple(self.fonts,'display',19,'bold')).pack(anchor='w')
        tk.Label(wrap,text=tr('profiles_intro'),bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',10),justify='left',anchor='w',wraplength=860).pack(anchor='w',pady=(4,12))
        frame,tree=self._tree_widget(wrap,('name','source','args','note'),(tr('profiles_col_name'),tr('profiles_col_source'),tr('profiles_col_arguments'),tr('profiles_col_note')),(210,115,220,300),height=12)
        frame.pack(fill='both',expand=True)
        footer=tk.Frame(w,bg=BG);footer.pack(side='bottom',fill='x',padx=24,pady=(12,16))
        feedback=tk.StringVar(value='');tk.Label(wrap,textvariable=feedback,bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',9),anchor='w').pack(fill='x',pady=(6,0))
        tree_map={}
        def refresh_tree(select_id=None):
            tree.delete(*tree.get_children());tree_map.clear()
            try:current=perfis.load_profiles()
            except Exception as exc:
                messagebox.showerror(tr('profile_library_error_title'),str(exc),parent=w);return
            custom_ids={p.get('id') for p in self._custom_profile_updates()}
            for p in current:
                iid=p['id'];tree_map[iid]=p
                tree.insert('','end',iid=iid,values=(p.get('name',''),tr('profiles_source_custom' if p.get('id') in custom_ids else 'profiles_source_builtin'),str(p.get('arguments') or '—'),p.get('note','')))
            if select_id and select_id in tree_map:tree.selection_set(select_id);tree.see(select_id)
        def selected_profile():
            sel=tree.selection()
            if not sel:
                messagebox.showinfo(tr('profiles_window_title'),tr('profiles_no_selection'),parent=w);return None
            return tree_map.get(sel[0])
        def save_updates(updates,message,select_id=None):
            try:self._write_custom_profiles(updates)
            except Exception as exc:
                messagebox.showerror(tr('profiles_window_title'),str(exc),parent=w);return False
            feedback.set(message);refresh_tree(select_id);return True
        def new_profile():
            existing={p['id'] for p in tree_map.values()}
            profile=self._profile_editor_dialog({'filename_regex':'','product_regex':'','publisher_regex':'','arguments':'','source':'personalizado','note':''},tr('profiles_editor_title_new'),existing)
            if not profile:return
            updates=self._custom_profile_updates();updates=[u for u in updates if u.get('id')!=profile['id']]+[profile]
            save_updates(updates,tr('profile_saved'),profile['id'])
        def edit_profile():
            p=selected_profile()
            if not p:return
            existing={x['id'] for x in tree_map.values()}
            updated=self._profile_editor_dialog(dict(p),tr('profiles_editor_title_edit',name=p['name']),existing,original_id=p['id'])
            if not updated:return
            updates=self._custom_profile_updates();updates=[u for u in updates if u.get('id')!=updated['id']]+[updated]
            save_updates(updates,tr('profile_saved'),updated['id'])
        def duplicate_profile():
            p=selected_profile()
            if not p:return
            existing={x['id'] for x in tree_map.values()}
            base=dict(p);candidate=p['id']+'-copia';n=2
            while candidate in existing:candidate=p['id']+f'-copia{n}';n+=1
            base['id']=candidate;base['name']=p['name']+' (cópia)';base['source']='personalizado'
            updated=self._profile_editor_dialog(base,tr('profiles_editor_title_dup',name=p['name']),existing)
            if not updated:return
            updates=self._custom_profile_updates();updates=[u for u in updates if u.get('id')!=updated['id']]+[updated]
            save_updates(updates,tr('profile_saved'),updated['id'])
        def delete_profile():
            p=selected_profile()
            if not p:return
            updates=self._custom_profile_updates();custom_ids={u.get('id') for u in updates}
            if p['id'] not in custom_ids:
                messagebox.showinfo(tr('profiles_confirm_delete_title'),tr('profiles_builtin_delete'),parent=w);return
            if not messagebox.askyesno(tr('profiles_confirm_delete_title'),tr('profiles_confirm_delete',name=p['name']),parent=w):return
            save_updates([u for u in updates if u.get('id')!=p['id']],tr('profiles_btn_delete'),None)
        def restore_profile():
            p=selected_profile()
            if not p:return
            updates=self._custom_profile_updates();custom_ids={u.get('id') for u in updates}
            if p['id'] not in custom_ids:
                messagebox.showinfo(tr('profiles_restore_confirm_title'),tr('profiles_builtin_delete'),parent=w);return
            if not messagebox.askyesno(tr('profiles_restore_confirm_title'),tr('profiles_restore_confirm',name=p['name']),parent=w):return
            save_updates([u for u in updates if u.get('id')!=p['id']],tr('profiles_btn_restore'),None)
        def import_profiles():
            path=filedialog.askopenfilename(parent=w,title=tr('profiles_btn_import'),filetypes=[(tr('filetype_json'),'*.json')])
            if not path:return
            try:
                data=json.loads(Path(path).read_text(encoding='utf-8'))
                if not isinstance(data,list):raise ValueError('Lista JSON esperada.')
                cleaned=[]
                for item in data:
                    if not isinstance(item,dict) or not all(isinstance(item.get(k),str) for k in ('id','name','filename_regex','product_regex','publisher_regex','source','note')):
                        raise ValueError('Campos obrigatórios ausentes.')
                    if not __import__('re').fullmatch(r'[a-z0-9][a-z0-9-]*',item['id']):raise ValueError('ID inválido: '+str(item.get('id')))
                    for key in ('filename_regex','product_regex','publisher_regex'):__import__('re').compile(item[key],__import__('re').I)
                    if item.get('arguments') is not None and not isinstance(item['arguments'],str):raise ValueError('Argumentos inválidos.')
                    cleaned.append({k:item.get(k) for k in ('id','name','filename_regex','product_regex','publisher_regex','arguments','source','note')})
            except Exception as exc:
                messagebox.showerror(tr('profiles_window_title'),tr('profiles_import_invalid',exc=str(exc)),parent=w);return
            updates=self._custom_profile_updates();by_id={u.get('id'):u for u in updates}
            for item in cleaned:by_id[item['id']]=item
            save_updates(list(by_id.values()),tr('profiles_imported',count=len(cleaned)))
        def export_profiles():
            path=filedialog.asksaveasfilename(parent=w,title=tr('profiles_btn_export'),initialfile='perfis-central-instalacao.json',defaultextension='.json',filetypes=[(tr('filetype_json'),'*.json')])
            if not path:return
            try:
                write_json(Path(path),list(tree_map.values()))
                messagebox.showinfo(tr('profiles_window_title'),tr('profiles_exported',path=path),parent=w)
            except Exception as exc:messagebox.showerror(tr('profiles_window_title'),str(exc),parent=w)
        actions=[(tr('profiles_btn_new'),new_profile,'soft'),(tr('profiles_btn_edit'),edit_profile,'secondary'),(tr('profiles_btn_duplicate'),duplicate_profile,'secondary'),(tr('profiles_btn_delete'),delete_profile,'secondary'),(tr('profiles_btn_restore'),restore_profile,'secondary'),(tr('profiles_btn_import'),import_profiles,'secondary'),(tr('profiles_btn_export'),export_profiles,'secondary')]
        for text,cmd,kind in actions:
            self.button(footer,text,cmd,kind=kind,height=32 if kind!='soft' else 36).pack(side='left',padx=(0,6))
        self.button(footer,tr('btn_close'),w.destroy,primary=True,height=36).pack(side='right')
        w.bind('<Escape>',lambda e:w.destroy())
        refresh_tree()
        tree.bind('<Double-1>',lambda e:edit_profile())
        self._center_sized_dialog(w,1020,650)

    # ---------- cadastro em lote e adicionar pasta ----------
    def _draft_item(self,p):
        ext=p.suffix.lower()
        return dict(name=p.stem,source=str(p),selected=True,action='Extrair' if ext in ARCHIVES else 'Instalar',dest=str(self.base/p.stem),inner='',args='',silent=False,status=tr('status_ready_short'),portable='',desktop=False,startmenu=False,password='',description='',icon='',profile_id='',profile_name='',profile_source='',profile_note='',profile_applied=False)

    def _add_paths(self,paths):
        if self.busy:return
        valid=[]
        for p in paths:
            p=Path(p)
            if p.suffix.lower() not in ARCHIVES+('.exe','.msi'):
                messagebox.showwarning(tr('msg_format_title'),tr('msg_format_unsupported',name=p.name));continue
            valid.append(p)
        if not valid:return
        if len(valid)==1:
            item=self._draft_item(valid[0]);self.items.append(item);self.active=len(self.items)-1
            self.save();self.refresh()
            if not self.edit():
                for pos,current in enumerate(self.items):
                    if current is item:self.items.pop(pos);break
                self.active=None;self.save();self.refresh()
            return
        drafts=[self._draft_item(p) for p in valid];meta={}
        exe=[(i,item) for i,item in enumerate(drafts) if Path(item['source']).suffix.lower()=='.exe']
        for step,(i,item) in enumerate(exe,1):
            try:
                self.info.set(tr('batch_scanning',current=step,total=len(exe)));self.update_idletasks()
            except tk.TclError:pass
            try:hit=self._detect_batch_profile(item)
            except Exception:hit=None
            if hit:meta[i]=hit
        self.info.set(tr('status_ready'))
        self._show_batch_dialog(drafts,meta)

    def _show_batch_dialog(self,drafts,meta):
        w=tk.Toplevel(self);w.title(tr('batch_title'));w.configure(bg=BG);w.transient(self);w.grab_set();self._style_dialog(w)
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=24,pady=(20,0))
        tk.Label(wrap,text=tr('batch_title'),bg=BG,fg=TEXT,font=ui.font_tuple(self.fonts,'display',19,'bold')).pack(anchor='w')
        tk.Label(wrap,text=tr('batch_summary',count=len(drafts)),bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',10)).pack(anchor='w',pady=(4,12))
        frame,tree=self._tree_widget(wrap,('name','type','profile','action'),(tr('batch_col_name'),tr('batch_col_type'),tr('batch_col_profile'),tr('batch_col_action')),(350,90,260,170),height=12)
        frame.pack(fill='both',expand=True)
        for i,item in enumerate(drafts):
            hit=meta.get(i);profile_name=hit['profile']['name'] if hit else tr('batch_profile_none')
            tree.insert('','end',iid=str(i),values=(Path(item['source']).name,Path(item['source']).suffix.upper().lstrip('.'),profile_name,action_label(item['action'])))
        apply_var=tk.BooleanVar(value=bool(meta))
        if meta:
            ui.RoundCheck(wrap,apply_var,text=tr('batch_apply_profiles'),tokens=THEME,font=ui.font_tuple(self.fonts,'ui',10),bg=BG,size=18).pack(anchor='w',pady=(10,2))
        tk.Label(wrap,text=tr('batch_note'),bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',9),justify='left',anchor='w',wraplength=820).pack(anchor='w',pady=(8,0))
        result={'mode':None,'apply':False}
        def finish(mode):
            result['mode']=mode;result['apply']=bool(apply_var.get()) if meta else False;w.destroy()
        footer=tk.Frame(w,bg=BG);footer.pack(side='bottom',fill='x',padx=24,pady=(12,18))
        self.button(footer,tr('btn_cancel'),w.destroy).pack(side='left')
        self.button(footer,tr('batch_btn_add'),lambda:finish('add'),primary=True,height=38).pack(side='right')
        self.button(footer,tr('batch_btn_later'),lambda:finish('later'),height=38).pack(side='right',padx=(0,10))
        self.button(footer,tr('batch_btn_review'),lambda:finish('review'),height=38).pack(side='right',padx=(0,10))
        w.bind('<Escape>',lambda e:w.destroy())
        self._center_sized_dialog(w,940,610)
        self.wait_window(w)
        if result['mode']=='add':
            for i,item in enumerate(drafts):
                hit=meta.get(i)
                if result['apply'] and hit:self._apply_batch_profile(item,hit)
                self.items.append(item)
            self.active=len(self.items)-1;self.save();self.refresh()
            self._set_status(tr('batch_added',count=len(drafts)))
        elif result['mode']=='later':
            for item in drafts:self.items.append(item)
            self.active=len(self.items)-1;self.save();self.refresh()
            self._set_status(tr('batch_added',count=len(drafts)))
        elif result['mode']=='review':
            added=0
            for i,item in enumerate(drafts):
                hit=meta.get(i)
                if hit:self._apply_batch_profile(item,hit)
                self.items.append(item);self.active=len(self.items)-1;self.save();self.refresh()
                saved=self.edit()
                if saved:added+=1
                else:
                    for pos,current in enumerate(self.items):
                        if current is item:self.items.pop(pos);break
                    self.active=None;self.save();self.refresh()
            if added:self._set_status(tr('batch_added',count=added))

    # ---------- configuração unificada Básico/Avançado ----------
    def edit(self):
        if self.busy:return False
        item=self._current_item()
        if item is None:
            messagebox.showinfo(tr('msg_select_item_title'),tr('msg_select_item'));return False
        return self._open_item_editor(item)

    def _open_item_editor(self,item):
        if item.get('password_enc'):
            if not self._ensure_vault_unlocked():return False
            if item.get('password_enc') and self._vault_key:
                try:
                    item['password']=cripto.decrypt_password(self._vault_key,item['password_enc']);item.pop('password_enc',None)
                except cripto.VaultError:
                    messagebox.showerror(tr('vault_title'),tr('vault_corrupt_or_wrong'));return False
        tokens=THEME;fonts=self.fonts
        w=tk.Toplevel(self);w.title(tr('msg_edit_window',name=item.get('name','')));w.configure(bg=BG);w.transient(self);w.grab_set();self._style_dialog(w)
        w.minsize(820,560)
        header=tk.Frame(w,bg=BG);header.pack(fill='x',padx=24,pady=(20,8))
        tk.Label(header,text=tr('msg_edit_title'),bg=BG,fg=TEXT,font=ui.font_tuple(fonts,'display',19,'bold')).pack(anchor='w')
        tk.Label(header,text=tr('edit_subtitle'),bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',10)).pack(anchor='w',pady=(3,0))
        footer=tk.Frame(w,bg=BG);footer.pack(side='bottom',fill='x',padx=24,pady=(10,16))
        outer=tk.Frame(w,bg=BG);outer.pack(fill='both',expand=True,padx=18,pady=(2,0))
        canvas=tk.Canvas(outer,bg=BG,highlightthickness=0);scroll=ttk.Scrollbar(outer,command=canvas.yview)
        canvas.configure(yscrollcommand=scroll.set);scroll.pack(side='right',fill='y');canvas.pack(side='left',fill='both',expand=True)
        body=tk.Frame(canvas,bg=BG);window=canvas.create_window((0,0),window=body,anchor='nw')
        body.bind('<Configure>',lambda e:canvas.configure(scrollregion=canvas.bbox('all')))
        canvas.bind('<Configure>',lambda e:canvas.itemconfigure(window,width=e.width))
        def wheel(e):canvas.yview_scroll(-int(e.delta/120),'units');return 'break'
        w.bind('<MouseWheel>',wheel)
        ext=Path(str(item.get('source',''))).suffix.lower()
        name=tk.StringVar(value=str(item.get('name','')))
        description=tk.StringVar(value=str(item.get('description','')))
        source=tk.StringVar(value=str(item.get('source','')))
        current_action=item.get('action','Instalar')
        action_var=tk.StringVar(value=action_label(current_action if current_action in ACTIONS else 'Instalar'))
        action_choices=[action_label(a) for a in ACTIONS]
        dest=tk.StringVar(value=str(item.get('dest','')))
        args=tk.StringVar(value=str(item.get('args','')))
        silent=tk.BooleanVar(value=bool(item.get('silent',ext=='.msi')))
        inner=tk.StringVar(value=str(item.get('inner','')))
        portable=tk.StringVar(value=str(item.get('portable','')))
        password=tk.StringVar(value=str(item.get('password','')))
        icon=tk.StringVar(value=str(item.get('icon','')))
        desktop=tk.BooleanVar(value=bool(item.get('desktop',False)))
        startmenu=tk.BooleanVar(value=bool(item.get('startmenu',False)))
        show_adv=tk.BooleanVar(value=self.interface_mode=='advanced')
        profile_state={k:item.get(k,'') or '' for k in ('profile_id','profile_name','profile_source','profile_note','profile_applied')}
        if not isinstance(profile_state.get('profile_applied'),bool):profile_state['profile_applied']=False
        basic=tk.Frame(body,bg=BG);basic.pack(fill='x',padx=14,pady=(4,0));basic.columnconfigure(1,weight=1)
        def label(parent,text,row):
            tk.Label(parent,text=text,bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',10)).grid(row=row,column=0,sticky='w',padx=(0,12),pady=6)
        def entry(parent,var,row,show=''):
            widget=ttk.Entry(parent,textvariable=var,show=show);widget.grid(row=row,column=1,sticky='ew',pady=6,padx=(0,8));return widget
        def button(parent,text,cmd,row,padx=(8,0)):
            widget=self.button(parent,text,cmd,height=32);widget.grid(row=row,column=2,sticky='w',padx=padx,pady=4);return widget
        label(basic,tr('field_name'),0);entry(basic,name,0)
        label(basic,tr('field_description'),1);entry(basic,description,1)
        label(basic,tr('field_source'),2);source_entry=entry(basic,source,2)
        label(basic,tr('field_action'),3)
        action_entry=ttk.Combobox(basic,textvariable=action_var,values=action_choices,state='readonly');action_entry.grid(row=3,column=1,sticky='ew',pady=6,padx=(0,8))
        label(basic,tr('field_dest'),4);dest_entry=entry(basic,dest,4)
        args_label=tk.Label(basic,text=tr('field_args_exe'),bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',10));args_label.grid(row=5,column=0,sticky='w',padx=(0,12),pady=6)
        args_entry=ttk.Entry(basic,textvariable=args);args_entry.grid(row=5,column=1,sticky='ew',pady=6,padx=(0,8))
        silent_check=ui.RoundCheck(basic,silent,text=tr('field_silent'),tokens=tokens,font=ui.font_tuple(fonts,'ui',10),bg=BG,size=18)
        silent_check.grid(row=6,column=0,columnspan=3,sticky='w',pady=6,padx=(0,10))
        profile_text=tk.StringVar(value='')
        profile_note=tk.Label(basic,textvariable=profile_text,bg=BG,fg=MUTED,font=ui.font_tuple(fonts,'ui',9),justify='left',anchor='w',wraplength=790)
        profile_note.grid(row=7,column=0,columnspan=3,sticky='w',pady=(2,6),padx=(0,8))
        advanced=tk.Frame(body,bg=BG);advanced.columnconfigure(1,weight=1)
        label(advanced,tr('field_inner'),0);entry(advanced,inner,0)
        label(advanced,tr('field_portable'),1);portable_entry=entry(advanced,portable,1)
        label(advanced,tr('field_password'),2);password_entry=entry(advanced,password,2,show='*')
        show_pw=tk.BooleanVar(value=False)
        ui.RoundCheck(advanced,show_pw,command=lambda:password_entry.configure(show='' if show_pw.get() else '*'),tokens=tokens,font=ui.font_tuple(fonts,'ui',10),text=tr('field_show_password'),bg=BG,size=18).grid(row=2,column=2,sticky='w',padx=(4,0),pady=4)
        label(advanced,tr('field_icon'),3);icon_entry=entry(advanced,icon,3)
        portable_btn=None;icon_btn=None
        def pick_source():
            path=filedialog.askopenfilename(parent=w,filetypes=[('Instaladores e compactados','*.exe *.msi *.zip *.7z *.rar *.tar *.gz *.bz2 *.xz'),('Todos','*.*')])
            if not path:return
            source.set(path)
            if not name.get().strip():name.set(Path(path).stem)
            if not dest.get().strip():dest.set(str(self.base/Path(path).stem))
            refresh_kind()
        def pick_dest():
            path=filedialog.askdirectory(parent=w,initialdir=dest.get() or str(self.base))
            if path:dest.set(path)
        def pick_exe():
            path=filedialog.askopenfilename(parent=w,initialdir=dest.get(),filetypes=[('Executável','*.exe')])
            if not path:return
            try:portable.set(str(Path(path).resolve().relative_to(Path(dest.get()).resolve())))
            except ValueError:messagebox.showerror(tr('msg_edit_title_error'),tr('msg_portable_error'),parent=w)
        def pick_icon():
            if Image is None:return messagebox.showinfo(tr('msg_edit_title_error'),tr('msg_pillow_info'),parent=w)
            path=filedialog.askopenfilename(parent=w,filetypes=[('Imagens','*.png *.jpg *.jpeg')])
            if path:icon.set(path)
        button(basic,tr('btn_choose'),pick_source,2);button(basic,tr('btn_choose'),pick_dest,4)
        suggest_btn=self.button(basic,tr('btn_suggest_profile'),lambda:suggest_profile(),height=32)
        suggest_btn.grid(row=5,column=2,sticky='w',padx=(8,0),pady=4)
        def profile_status():
            if profile_state.get('profile_name'):
                return tr('profile_status_applied',name=profile_state['profile_name'],note=profile_state.get('profile_note') or profile_state.get('profile_source',''))
            current_ext=Path(source.get()).suffix.lower()
            if current_ext=='.msi':return tr('profile_status_msi')
            if current_ext=='.exe':return tr('profile_status_manual')
            return tr('profile_status_archive')
        def refresh_kind():
            current_ext=Path(source.get()).suffix.lower()
            if current_ext=='.msi':
                args_label.configure(text=tr('field_args_msi'));silent_check.grid();suggest_btn.grid_remove()
            elif current_ext=='.exe':
                args_label.configure(text=tr('field_args_exe'));silent_check.grid_remove();suggest_btn.grid()
            else:
                args_label.configure(text=tr('field_args_exe'));silent_check.grid_remove();suggest_btn.grid_remove()
            profile_text.set(profile_status())
        def suggest_profile():
            probe=dict(item)
            probe.update(name=name.get().strip(),description=description.get().strip(),source=source.get().strip(),args=args.get())
            outcome=self._profile_suggestion(probe,parent=w)
            if outcome=='applied':
                args.set(probe.get('args',''))
                for key in ('profile_id','profile_name','profile_source','profile_note','profile_applied'):profile_state[key]=probe.get(key,'')
                refresh_kind()
            elif outcome=='manual':
                profile_text.set(profile_status())
        def toggle_adv():
            show_adv.set(not show_adv.get())
            if show_adv.get():
                advanced.pack(fill='x',padx=14,pady=(4,10));adv_btn.configure(text=tr('btn_hide_advanced'))
            else:
                advanced.pack_forget();adv_btn.configure(text=tr('btn_show_advanced'))
            self._center_sized_dialog(w,960,860 if show_adv.get() else 660)
        adv_btn=self.button(basic,tr('btn_hide_advanced' if show_adv.get() else 'btn_show_advanced'),toggle_adv,kind='secondary',height=32)
        adv_btn.grid(row=8,column=0,columnspan=3,sticky='w',pady=(4,6))
        portable_btn=button(advanced,tr('btn_choose_exe'),pick_exe,1)
        iconbar=tk.Frame(advanced,bg=BG);iconbar.grid(row=3,column=2,sticky='w',padx=(8,0),pady=4)
        self.button(iconbar,tr('btn_choose'),pick_icon,height=32).pack(side='left')
        self.button(iconbar,tr('btn_clear'),lambda:icon.set(''),kind='ghost',height=32).pack(side='left',padx=(4,0))
        ui.RoundCheck(advanced,desktop,tokens=tokens,font=ui.font_tuple(fonts,'ui',10),text=tr('field_desktop'),bg=BG,size=19).grid(row=4,column=0,columnspan=3,padx=(0,10),sticky='w',pady=6)
        ui.RoundCheck(advanced,startmenu,tokens=tokens,font=ui.font_tuple(fonts,'ui',10),text=tr('field_startmenu'),bg=BG,size=19).grid(row=5,column=0,columnspan=3,padx=(0,10),sticky='w',pady=6)
        hint=tk.Frame(advanced,bg=tokens['surface'],highlightthickness=1,highlightbackground=BORDER)
        hint.grid(row=6,column=0,columnspan=3,sticky='ew',pady=(10,6),padx=(0,8))
        tk.Frame(hint,bg=BLUE,width=3).pack(side='left',fill='y')
        tk.Label(hint,text=tr('field_hint'),bg=tokens['surface'],fg=MUTED,font=ui.font_tuple(fonts,'ui',9),justify='left',anchor='w',wraplength=740,padx=12,pady=8).pack(side='left',fill='x',expand=True)
        refresh_kind()
        if show_adv.get():advanced.pack(fill='x',padx=14,pady=(4,10))
        result={'saved':False}
        def accept():
            try:
                canonical=next((a for a in ACTIONS if action_label(a)==action_var.get()),item.get('action','Instalar'))
                data={'name':name.get().strip(),'description':description.get().strip(),'source':source.get().strip(),'action':canonical,'dest':dest.get().strip(),'inner':inner.get().strip(),'args':args.get().strip(),'portable':portable.get().strip(),'icon':icon.get().strip()}
                if not data['name'] or not Path(data['source']).is_file():raise ValueError(tr('msg_edit_invalid'))
                if Path(data['source']).suffix.lower() not in ARCHIVES+('.exe','.msi'):raise ValueError(tr('msg_edit_format'))
                if data['action'] not in ACTIONS:raise ValueError(tr('msg_edit_action'))
                if data['action']!='Instalar' and not data['dest']:raise ValueError(tr('msg_edit_dest_required'))
                if data['action']=='Extrair e instalar':internal(data['dest'],data['inner'])
                if desktop.get() or startmenu.get():
                    if data['action']=='Instalar':raise ValueError(tr('msg_edit_shortcut_install'))
                    if internal(data['dest'],data['portable']).suffix.lower()!='.exe':raise ValueError(tr('msg_edit_portable_exe'))
                if data['icon'] and data['icon']!=item.get('icon',''):
                    if Image is None:raise ValueError(tr('msg_edit_pillow'))
                    with Image.open(data['icon']) as im:
                        if im.format not in ('PNG','JPEG'):raise ValueError(tr('msg_edit_image_format'))
                        normalized=ImageOps.exif_transpose(im).convert('RGBA');normalized.thumbnail((256,256),Image.Resampling.LANCZOS)
                        owned=ICONS/(uuid.uuid4().hex+'.png');normalized.save(owned)
                    data['icon']=str(owned)
                data['password']=password.get()
                if data['password'] and not self._ensure_vault_unlocked():return
                item.update(data,silent=silent.get(),desktop=desktop.get(),startmenu=startmenu.get(),status=tr('status_ready_short'))
                item.update(profile_state)
                if not self.save():return
                self.refresh()
                self._set_status(tr('msg_item_saved',name=self._short_name(data['name'])))
                result['saved']=True;w.destroy()
            except Exception as exc:messagebox.showerror(tr('msg_edit_title_error'),str(exc),parent=w)
        self.button(footer,tr('btn_cancel'),w.destroy).pack(side='left')
        self.button(footer,tr('btn_save'),accept,primary=True,height=38).pack(side='right')
        w.bind('<Escape>',lambda e:w.destroy())
        self._center_sized_dialog(w,960,860 if show_adv.get() else 660)
        self.wait_window(w)
        return result['saved']

    # ---------- simulação, histórico, logs, backups, kits, catálogos, relatório e atualizações ----------
    def simulate_selected(self):
        if self.busy:return
        jobs=[(n,dict(i)) for n,i in enumerate(self.items) if i.get('selected')]
        if not jobs:
            messagebox.showinfo(tr('simulate_window_title'),tr('simulate_empty'));return
        previews=services.simulate_jobs(jobs,tr,LOGS)
        blocks=[]
        for preview in previews:
            blocks.append(preview['header'])
            blocks.extend('    '+line for line in preview['lines'])
            blocks.append('')
        text='\n'.join(blocks).rstrip()
        try:
            stamp=datetime.datetime.now().strftime('[%H:%M:%S] ')
            block=stamp+tr('simulate_log_header')+'\n'+text+'\n'
            with self.logfile.open('a',encoding='utf-8') as handle:handle.write(block)
            self._log_lines.append(block)
            self.log.configure(state='normal');self.log.insert('end',block);self.log.see('end');self.log.configure(state='disabled')
        except (OSError,tk.TclError):pass
        w=tk.Toplevel(self);w.title(tr('simulate_window_title'));w.configure(bg=BG);w.transient(self);w.grab_set();self._style_dialog(w)
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=24,pady=(20,0))
        tk.Label(wrap,text=tr('simulate_title'),bg=BG,fg=TEXT,font=ui.font_tuple(self.fonts,'display',18,'bold')).pack(anchor='w')
        tk.Label(wrap,text=tr('simulate_intro'),bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',10),justify='left',anchor='w',wraplength=860).pack(anchor='w',pady=(4,10))
        text_frame=tk.Frame(wrap,bg=BG);text_frame.pack(fill='both',expand=True)
        viewer=tk.Text(text_frame,wrap='word',bg=THEME['log_bg'],fg=THEME['log_fg'],insertbackground=THEME['log_fg'],relief='flat',padx=14,pady=12,font=ui.font_tuple(self.fonts,'mono',9),height=16)
        sb=ttk.Scrollbar(text_frame,orient='vertical',command=viewer.yview,style='Log.Vertical.TScrollbar');viewer.configure(yscrollcommand=sb.set);sb.pack(side='right',fill='y');viewer.pack(side='left',fill='both',expand=True)
        viewer.insert('1.0',text);viewer.configure(state='disabled')
        footer=tk.Frame(w,bg=BG);footer.pack(side='bottom',fill='x',padx=24,pady=(12,18))
        self.button(footer,tr('btn_close'),w.destroy).pack(side='left')
        def copy_preview():
            self._copy_to_clipboard(text);self._set_status(tr('simulate_copied'))
        self.button(footer,tr('simulate_btn_copy'),copy_preview,primary=True,height=38).pack(side='right')
        w.bind('<Escape>',lambda e:w.destroy())
        self._center_sized_dialog(w,960,660)

    def open_history(self):
        if self.busy:return
        records=load_history();row_map={}
        w=tk.Toplevel(self);w.title(tr('history_window_title'));w.configure(bg=BG);w.transient(self);w.grab_set();self._style_dialog(w)
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=24,pady=(20,0))
        tk.Label(wrap,text=tr('history_window_title'),bg=BG,fg=TEXT,font=ui.font_tuple(self.fonts,'display',19,'bold')).pack(anchor='w')
        tk.Label(wrap,text=tr('history_intro'),bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',10),justify='left',anchor='w',wraplength=920).pack(anchor='w',pady=(4,10))
        filter_row=tk.Frame(wrap,bg=BG);filter_row.pack(fill='x',pady=(0,8))
        tk.Label(filter_row,text=tr('history_filter_label'),bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',9)).pack(side='left',padx=(0,6))
        filter_codes=['all','success','error'];filter_labels=[tr('history_filter_all'),tr('history_filter_success'),tr('history_filter_error')]
        filter_var=tk.StringVar(value=filter_labels[0])
        combo=ttk.Combobox(filter_row,textvariable=filter_var,values=filter_labels,state='readonly',width=14);combo.pack(side='left')
        feedback=tk.StringVar(value='')
        tk.Label(filter_row,textvariable=feedback,bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',9),anchor='w').pack(side='left',padx=(14,0))
        frame,tree=self._tree_widget(wrap,('when','item','action','result','duration','code','log'),(tr('history_col_when'),tr('history_col_item'),tr('history_col_action'),tr('history_col_result'),tr('history_col_duration'),tr('history_col_code'),tr('history_col_log')),(145,200,130,140,80,75,210),height=13)
        tree.tag_configure('error',foreground=THEME['error'])
        tree.tag_configure('success',foreground=THEME['success'])
        tree.tag_configure('warning',foreground=THEME['warning'])
        frame.pack(fill='both',expand=True)
        def status_text(status):
            return tr('history_status_'+status) if status in ('success','warning','error') else str(status or '')
        def refresh_history(select=None):
            tree.delete(*tree.get_children());row_map.clear()
            wanted=filter_codes[filter_labels.index(filter_var.get())] if filter_var.get() in filter_labels else 'all'
            for record in reversed(records):
                status=str(record.get('status',''))
                if wanted=='success' and status not in ('success','warning'):continue
                if wanted=='error' and status!='error':continue
                iid=str(len(row_map));row_map[iid]=record
                when=str(record.get('timestamp','')).replace('T',' ')[:19]
                tree.insert('','end',iid=iid,values=(when,record.get('name',''),action_label(record.get('action','')),status_text(status),services.format_duration(record.get('duration',0)),str(record.get('exit_code')) if record.get('exit_code') is not None else '—',Path(str(record.get('logfile',''))).name if record.get('logfile') else '—'),tags=(status,))
            children=tree.get_children()
            if children:
                target=select if select in children else children[0];tree.selection_set(target);tree.see(target)
            else:feedback.set(tr('history_empty'))
        def selected_record():
            sel=tree.selection()
            if not sel:
                messagebox.showinfo(tr('history_window_title'),tr('history_no_selection'),parent=w);return None
            return row_map.get(sel[0])
        def record_text(record):
            status=str(record.get('status',''))
            return '\n'.join([
                tr('history_col_when')+': '+str(record.get('timestamp','')),
                tr('history_col_item')+': '+str(record.get('name','')),
                tr('history_col_action')+': '+action_label(record.get('action','')),
                tr('history_col_result')+': '+status_text(status),
                tr('history_col_duration')+': '+services.format_duration(record.get('duration',0)),
                tr('history_col_code')+': '+str(record.get('exit_code') if record.get('exit_code') is not None else '—'),
                tr('history_col_log')+': '+str(record.get('logfile','')),
                tr('report_col_source')+': '+str(record.get('source','')),
                tr('report_col_message')+': '+str(record.get('message','')),
            ])
        def open_log():
            record=selected_record()
            if not record:return
            path=str(record.get('logfile',''))
            if path and Path(path).is_file():self.open_log_viewer(path)
            else:messagebox.showinfo(tr('log_viewer_title'),tr('log_viewer_empty'),parent=w)
        def copy_details():
            record=selected_record()
            if not record:return
            self._copy_to_clipboard(record_text(record));feedback.set(tr('history_copied'));self._set_status(tr('history_copied'))
        def clear_history():
            if not messagebox.askyesno(tr('history_clear_title'),tr('history_clear_confirm'),parent=w):return
            save_history([]);records.clear();self._run_failed_keys=set();refresh_history();feedback.set(tr('history_cleared'));self._set_status(tr('history_cleared'))
        def retry_from_history():
            w.destroy();self.retry_failed()
        def export_from_history():
            self.export_report(parent=w)
        filter_var.trace_add('write',lambda *a:refresh_history())
        combo.bind('<<ComboboxSelected>>',lambda e:refresh_history())
        tree.bind('<<TreeviewSelect>>',lambda e:feedback.set(''))
        footer=tk.Frame(w,bg=BG);footer.pack(side='bottom',fill='x',padx=24,pady=(12,16))
        for text,cmd,kind,height in [(tr('history_btn_open_log'),open_log,'soft',34),(tr('history_btn_retry'),retry_from_history,'secondary',34),(tr('history_btn_export_report'),export_from_history,'secondary',34),(tr('history_btn_copy'),copy_details,'secondary',34),(tr('history_btn_clear'),clear_history,'secondary',34)]:
            self.button(footer,text,cmd,kind=kind,height=height).pack(side='left',padx=(0,6))
        self.button(footer,tr('btn_close'),w.destroy,primary=True,height=36).pack(side='right')
        w.bind('<Escape>',lambda e:w.destroy())
        refresh_history()
        self._center_sized_dialog(w,1080,660)

    def retry_failed(self):
        if self.busy:return
        keys=set(self._run_failed_keys)
        history=load_history()
        if not keys:
            latest_run=None
            for record in reversed(history):
                if record.get('status')=='error':latest_run=record.get('run_id');break
            if latest_run:
                keys={(str(r.get('name','')),str(r.get('source',''))) for r in history if r.get('run_id')==latest_run and r.get('status')=='error'}
        matches=[i for i,item in enumerate(self.items) if (str(item.get('name','')),str(item.get('source',''))) in keys]
        if not matches:
            messagebox.showinfo(tr('history_window_title'),tr('history_retry_none'));return
        for item in self.items:item['selected']=False
        for i in matches:self.items[i]['selected']=True
        self.save();self.refresh();self._set_status(tr('history_retry_starting'))
        self.start()

    def export_report(self,parent=None):
        parent=parent or self
        records=load_history()
        if not records:
            messagebox.showinfo(tr('history_window_title'),tr('report_no_history'),parent=parent);return
        stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
        path=filedialog.asksaveasfilename(parent=parent,title=tr('dlg_report_save_title'),initialfile=f'relatorio-central-{stamp}.html',defaultextension='.html',filetypes=[(tr('report_format_html'),'*.html'),(tr('report_format_md'),'*.md'),(tr('report_format_json'),'*.json')])
        if not path:return
        target=Path(path);suffix=target.suffix.lower()
        fmt='json' if suffix=='.json' else 'md' if suffix in ('.md','.markdown') else 'html'
        try:
            content=services.build_report(records,fmt,tr,VERSION)
            target.parent.mkdir(parents=True,exist_ok=True);target.write_text(content,encoding='utf-8')
        except Exception as exc:
            messagebox.showerror(tr('history_window_title'),tr('report_error',exc=str(exc)),parent=parent);return
        self._set_status(tr('report_saved',path=str(target)))
        messagebox.showinfo(tr('history_window_title'),tr('report_saved',path=str(target)),parent=parent)

    def _latest_log_path(self):
        try:
            files=[p for p in LOGS.glob('*.log') if p.is_file()]
            if files:return max(files,key=lambda p:p.stat().st_mtime)
        except OSError:pass
        return self.logfile if self.logfile.exists() else None

    def open_log_viewer(self,path=None):
        previous=self.grab_current()
        if path is None:path=self._latest_log_path()
        if path is None:
            messagebox.showinfo(tr('log_viewer_title'),tr('log_viewer_empty'));return
        path=Path(path)
        if not path.is_file():
            messagebox.showinfo(tr('log_viewer_title'),tr('log_viewer_empty'));return
        try:content=path.read_text(encoding='utf-8',errors='replace')
        except OSError as exc:
            messagebox.showerror(tr('log_viewer_title'),str(exc));return
        w=tk.Toplevel(self);w.title(tr('log_viewer_title'));w.configure(bg=BG);w.transient(self);w.grab_set();self._style_dialog(w)
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=24,pady=(20,0))
        tk.Label(wrap,text=tr('log_viewer_title'),bg=BG,fg=TEXT,font=ui.font_tuple(self.fonts,'display',19,'bold')).pack(anchor='w')
        tk.Label(wrap,text=tr('log_viewer_file',name=path.name),bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',10)).pack(anchor='w',pady=(3,10))
        search_row=tk.Frame(wrap,bg=BG);search_row.pack(fill='x',pady=(0,8))
        tk.Label(search_row,text=tr('log_viewer_search_label'),bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',9)).pack(side='left',padx=(0,6))
        search_var=tk.StringVar()
        search_entry=ttk.Entry(search_row,textvariable=search_var,width=34);search_entry.pack(side='left',fill='x',expand=True)
        button_find=self.button(search_row,tr('log_viewer_search_next'),lambda:search_next(),height=32);button_find.pack(side='left',padx=(8,0))
        feedback=tk.StringVar(value='')
        tk.Label(wrap,textvariable=feedback,bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',9),anchor='w').pack(fill='x',pady=(0,4))
        text_frame=tk.Frame(wrap,bg=BG);text_frame.pack(fill='both',expand=True)
        viewer=tk.Text(text_frame,wrap='word',bg=THEME['log_bg'],fg=THEME['log_fg'],insertbackground=THEME['log_fg'],relief='flat',padx=14,pady=12,font=ui.font_tuple(self.fonts,'mono',9))
        viewer.tag_configure('search',background=THEME['accent'],foreground=THEME['on_accent'])
        sb=ttk.Scrollbar(text_frame,orient='vertical',command=viewer.yview,style='Log.Vertical.TScrollbar');viewer.configure(yscrollcommand=sb.set);sb.pack(side='right',fill='y');viewer.pack(side='left',fill='both',expand=True)
        viewer.insert('1.0',content if content else tr('log_viewer_empty'));viewer.configure(state='disabled')
        search_state={'last':'1.0','query':''}
        def search_next(event=None):
            query=search_var.get().strip()
            if not query:
                feedback.set('');return 'break'
            if search_state['query']!=query:
                search_state['query']=query;search_state['last']='1.0'
            viewer.tag_remove('search','1.0','end')
            start=search_state['last']
            pos=viewer.search(query,start,stopindex='end',nocase=True)
            if not pos and start!='1.0':pos=viewer.search(query,'1.0',stopindex='end',nocase=True)
            if not pos:
                feedback.set(tr('log_viewer_search_none'));return 'break'
            end=viewer.index(f'{pos}+{len(query)}c')
            viewer.tag_add('search',pos,end);viewer.see(pos);viewer.see(end)
            search_state['last']=end
            feedback.set('');return 'break'
        search_entry.bind('<Return>',search_next)
        def copy_all():
            self._copy_to_clipboard(content);feedback.set(tr('log_viewer_copied'));self._set_status(tr('log_viewer_copied'))
        def save_as():
            target_path=filedialog.asksaveasfilename(parent=w,title=tr('log_viewer_save'),initialfile=path.name,defaultextension='.log',filetypes=[('Log','*.log'),('Texto','*.txt'),('Todos','*.*')])
            if not target_path:return
            try:Path(target_path).write_text(content,encoding='utf-8')
            except OSError as exc:
                messagebox.showerror(tr('log_viewer_title'),str(exc),parent=w);return
            feedback.set(tr('log_viewer_saved',path=target_path));self._set_status(tr('log_viewer_saved',path=target_path))
        footer=tk.Frame(w,bg=BG);footer.pack(side='bottom',fill='x',padx=24,pady=(12,16))
        self.button(footer,tr('log_viewer_copy'),copy_all,kind='soft',height=36).pack(side='left')
        self.button(footer,tr('log_viewer_save'),save_as,kind='secondary',height=36).pack(side='left',padx=(8,0))
        self.button(footer,tr('btn_open_folder'),lambda:self._open_folder(path.parent),kind='secondary',height=36).pack(side='left',padx=(8,0))
        self.button(footer,tr('btn_close'),w.destroy,primary=True,height=36).pack(side='right')
        w.bind('<Escape>',lambda e:w.destroy())
        self._center_sized_dialog(w,1040,700)
        self.wait_window(w)
        if previous is not None and previous.winfo_exists():previous.grab_set()

    def _create_labeled_backup(self):
        if self.busy:return
        label=self._prompt_text(tr('backups_manual_title'),tr('backups_manual_prompt'),'backup')
        if label is None:return
        slug='-'.join(re.findall(r'[a-z0-9]+',self._norm_search(label)))[:40] or 'backup'
        stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
        try:
            BACKUPS.mkdir(parents=True,exist_ok=True)
            target=BACKUPS/f'catalogo-{stamp}-manual-{slug}.json'
            write_json(target,self.items)
        except Exception as exc:
            messagebox.showerror(tr('backups_manual_title'),str(exc));return
        self._set_status(tr('backups_manual_created',label=label))

    def open_backups_center(self):
        if self.busy:return
        entries=services.list_backups(BACKUPS);rows=[]
        for entry in entries:
            try:
                data=services.read_backup(entry['path']);error=None
            except Exception as exc:
                data=[];error=str(exc)
            rows.append({**entry,'items':data,'error':error})
        w=tk.Toplevel(self);w.title(tr('backups_window_title'));w.configure(bg=BG);w.transient(self);w.grab_set();self._style_dialog(w)
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=24,pady=(20,0))
        tk.Label(wrap,text=tr('backups_window_title'),bg=BG,fg=TEXT,font=ui.font_tuple(self.fonts,'display',19,'bold')).pack(anchor='w')
        tk.Label(wrap,text=tr('backups_intro'),bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',10),justify='left',anchor='w',wraplength=920).pack(anchor='w',pady=(4,10))
        frame,tree=self._tree_widget(wrap,('when','reason','items','file'),(tr('backups_col_when'),tr('backups_col_reason'),tr('backups_col_items'),tr('backups_col_file')),(170,290,70,360),height=13)
        frame.pack(fill='both',expand=True)
        for index,row in enumerate(rows):
            tree.insert('','end',iid=str(index),values=(row['when'].strftime('%d/%m/%Y %H:%M:%S'),services.backup_reason_label(row['reason'],tr),str(len(row['items'])) if not row['error'] else '—',row['path'].name))
        preview=tk.StringVar(value=tr('backups_preview_none') if not rows else tr('backups_preview'))
        preview_label=tk.Label(wrap,textvariable=preview,bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',9),justify='left',anchor='w',wraplength=920)
        preview_label.pack(fill='x',pady=(10,0))
        def update_preview(event=None):
            sel=tree.selection()
            if not sel:
                preview.set(tr('backups_preview_none'));return
            row=rows[int(sel[0])]
            if row['error']:
                preview.set(tr('backups_preview_error',exc=row['error']));return
            names=', '.join(str(item.get('name','?')) for item in row['items'][:8])
            if len(row['items'])>8:names+='…'
            preview.set(tr('backups_preview')+': '+tr('backups_preview_text',count=len(row['items']),names=names or '—'))
            self._backups_selected_row=row
        def selected_row():
            sel=tree.selection()
            if not sel:
                messagebox.showinfo(tr('backups_window_title'),tr('backups_no_selection'),parent=w);return None
            return rows[int(sel[0])]
        def restore_selected():
            row=selected_row()
            if not row:return
            when=row['when'].strftime('%d/%m/%Y %H:%M:%S')
            if not messagebox.askyesno(tr('msg_restore_backup_title'),tr('msg_restore_backup_confirm',when=when,path=str(row['path'])),parent=w):return
            w.destroy();self._restore_backup_file(row['path'],when=when)
        def create_manual():
            w.destroy();self._create_labeled_backup()
        tree.bind('<<TreeviewSelect>>',update_preview)
        if rows:
            tree.selection_set('0');update_preview()
        footer=tk.Frame(w,bg=BG);footer.pack(side='bottom',fill='x',padx=24,pady=(12,16))
        self.button(footer,tr('backups_btn_restore'),restore_selected,primary=True,height=38).pack(side='left')
        self.button(footer,tr('backups_btn_new'),create_manual,kind='secondary',height=36).pack(side='left',padx=(8,0))
        self.button(footer,tr('btn_open_folder'),lambda:self._open_folder(BACKUPS),kind='secondary',height=36).pack(side='left',padx=(8,0))
        self.button(footer,tr('btn_close'),w.destroy,primary=True,height=36).pack(side='right')
        w.bind('<Escape>',lambda e:w.destroy())
        self._center_sized_dialog(w,1060,650)

    def open_kits(self):
        if self.busy:return
        kits=load_kits()
        w=tk.Toplevel(self);w.title(tr('kits_window_title'));w.configure(bg=BG);w.transient(self);w.grab_set();self._style_dialog(w)
        wrap=tk.Frame(w,bg=BG);wrap.pack(fill='both',expand=True,padx=24,pady=(20,0))
        tk.Label(wrap,text=tr('kits_window_title'),bg=BG,fg=TEXT,font=ui.font_tuple(self.fonts,'display',19,'bold')).pack(anchor='w')
        tk.Label(wrap,text=tr('kits_intro'),bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',10),justify='left',anchor='w',wraplength=860).pack(anchor='w',pady=(4,10))
        frame,tree=self._tree_widget(wrap,('name','count','created'),(tr('kits_col_name'),tr('kits_col_count'),tr('kits_col_created')),(380,90,220),height=11)
        frame.pack(fill='both',expand=True)
        feedback=tk.StringVar(value=tr('kits_empty') if not kits else '')
        tk.Label(wrap,textvariable=feedback,bg=BG,fg=MUTED,font=ui.font_tuple(self.fonts,'ui',9),justify='left',anchor='w',wraplength=860).pack(fill='x',pady=(8,0))
        def refresh_kits(select=None):
            tree.delete(*tree.get_children())
            for index,kit in enumerate(kits):
                created=str(kit.get('created','')).replace('T',' ')[:16]
                tree.insert('','end',iid=str(index),values=(kit.get('name',''),len(kit.get('sources',[])),created or '—'))
            children=tree.get_children()
            if children:
                target=str(select) if select is not None and str(select) in children else children[0]
                tree.selection_set(target);tree.see(target)
            elif not feedback.get():feedback.set(tr('kits_empty'))
        def selected_index():
            sel=tree.selection()
            if not sel:
                messagebox.showinfo(tr('kits_window_title'),tr('kits_no_selection'),parent=w);return None
            return int(sel[0])
        def save_selection_as_kit():
            sources=[str(item.get('source','')) for item in self.items if item.get('selected')]
            if not sources:
                messagebox.showinfo(tr('kits_window_title'),tr('kits_empty_selection'),parent=w);return
            name=self._prompt_text(tr('kits_prompt_name_title'),tr('kits_prompt_name'),'')
            if name is None:return
            if any(str(k.get('name','')).casefold()==name.casefold() for k in kits):
                messagebox.showwarning(tr('kits_window_title'),tr('kits_name_exists'),parent=w);return
            kits.append({'name':name,'sources':sources,'created':datetime.datetime.now().isoformat(timespec='seconds')})
            err=save_kits(kits)
            if err:
                kits.pop();messagebox.showerror(tr('kits_window_title'),str(err),parent=w);return
            refresh_kits(len(kits)-1);feedback.set(tr('kits_saved',name=name,count=len(sources)))
        def apply_selected_kit():
            index=selected_index()
            if index is None:return
            kit=kits[index];source_set={str(s) for s in kit.get('sources',[])};matched=0
            for item in self.items:
                hit=str(item.get('source','')) in source_set;item['selected']=hit
                if hit:matched+=1
            self.save();self.refresh()
            missing=len(source_set)-matched
            message=tr('kits_applied',name=kit['name'],matched=matched,total=len(source_set))
            if missing:message+=' '+tr('kits_missing_items',count=missing)
            feedback.set(message);self._set_status(message)
        def rename_selected_kit():
            index=selected_index()
            if index is None:return
            old=kits[index];name=self._prompt_text(tr('kits_prompt_rename_title'),tr('kits_prompt_rename'),str(old.get('name','')))
            if name is None:return
            if any(pos!=index and str(k.get('name','')).casefold()==name.casefold() for pos,k in enumerate(kits)):
                messagebox.showwarning(tr('kits_window_title'),tr('kits_name_exists'),parent=w);return
            old_name=old['name'];old['name']=name
            err=save_kits(kits)
            if err:
                old['name']=old_name;messagebox.showerror(tr('kits_window_title'),str(err),parent=w);return
            refresh_kits(index);feedback.set(tr('kits_renamed',name=name))
        def delete_selected_kit():
            index=selected_index()
            if index is None:return
            kit=kits[index]
            if not messagebox.askyesno(tr('kits_confirm_delete_title'),tr('kits_confirm_delete',name=kit['name']),parent=w):return
            removed=kits.pop(index);err=save_kits(kits)
            if err:
                kits.insert(index,removed);messagebox.showerror(tr('kits_window_title'),str(err),parent=w);return
            refresh_kits();feedback.set(tr('kits_deleted'))
        def export_kits():
            path=filedialog.asksaveasfilename(parent=w,title=tr('kits_btn_export'),initialfile='kits-central-instalacao.json',defaultextension='.json',filetypes=[(tr('filetype_json'),'*.json')])
            if not path:return
            try:write_json(Path(path),{'kits':kits})
            except Exception as exc:
                messagebox.showerror(tr('kits_window_title'),str(exc),parent=w);return
            feedback.set(tr('kits_exported',path=path))
        def import_kits():
            path=filedialog.askopenfilename(parent=w,title=tr('kits_btn_import'),filetypes=[(tr('filetype_json'),'*.json')])
            if not path:return
            try:
                data=json.loads(Path(path).read_text(encoding='utf-8'))
                items=data.get('kits') if isinstance(data,dict) else data
                if not isinstance(items,list):raise ValueError('Lista de kits esperada.')
                cleaned=[]
                for kit in items:
                    if not isinstance(kit,dict) or not isinstance(kit.get('name'),str) or not kit['name'].strip() or not isinstance(kit.get('sources'),list) or not all(isinstance(s,str) for s in kit['sources']):raise ValueError('Kit inválido.')
                    cleaned.append({'name':kit['name'].strip(),'sources':list(kit['sources']),'created':str(kit.get('created',''))})
            except Exception as exc:
                messagebox.showerror(tr('kits_window_title'),tr('kits_import_invalid',exc=str(exc)),parent=w);return
            for imported in cleaned:
                existing=next((k for k in kits if str(k.get('name','')).casefold()==imported['name'].casefold()),None)
                if existing:existing.update(imported)
                else:kits.append(imported)
            err=save_kits(kits)
            if err:
                messagebox.showerror(tr('kits_window_title'),str(err),parent=w);return
            refresh_kits();feedback.set(tr('kits_imported',count=len(cleaned)))
        footer=tk.Frame(w,bg=BG);footer.pack(side='bottom',fill='x',padx=24,pady=(12,16))
        left=tk.Frame(footer,bg=BG);left.pack(side='left')
        row1=tk.Frame(left,bg=BG);row1.pack(anchor='w',pady=(0,6))
        row2=tk.Frame(left,bg=BG);row2.pack(anchor='w')
        self.button(row1,tr('kits_btn_apply'),apply_selected_kit,primary=True,height=36).pack(side='left',padx=(0,6))
        self.button(row1,tr('kits_btn_save'),save_selection_as_kit,kind='secondary',height=34).pack(side='left',padx=(0,6))
        self.button(row1,tr('kits_btn_rename'),rename_selected_kit,kind='secondary',height=34).pack(side='left',padx=(0,6))
        self.button(row1,tr('kits_btn_delete'),delete_selected_kit,kind='secondary',height=34).pack(side='left')
        self.button(row2,tr('kits_btn_export'),export_kits,kind='secondary',height=34).pack(side='left',padx=(0,6))
        self.button(row2,tr('kits_btn_import'),import_kits,kind='secondary',height=34).pack(side='left')
        self.button(footer,tr('btn_close'),w.destroy,primary=True,height=36).pack(side='right')
        w.bind('<Escape>',lambda e:w.destroy())
        refresh_kits()
        self._center_sized_dialog(w,980,650)

    def open_catalog(self):
        if self.busy:return
        path=filedialog.askopenfilename(parent=self,title=tr('dlg_open_catalog_title'),filetypes=[(tr('filetype_json'),'*.json')])
        if not path:return
        target=Path(path)
        try:
            if target.resolve()==self.catalog_path.resolve():return
        except OSError:pass
        try:data=services.read_backup(target)
        except Exception as exc:
            messagebox.showerror(tr('msg_catalog_error_title'),tr('catalog_open_error',exc=str(exc)));return
        prepared=self._prepare_loaded_items(data,require_vault=True)
        if prepared is None:return
        try:
            if not self.save():return
        except Exception as exc:
            messagebox.showerror(tr('msg_catalog_error_title'),tr('catalog_save_error',exc=str(exc)));return
        self.catalog_path=target;err=save_active_catalog(target)
        self.items=prepared;self.active=None;self._clear_undo();self.active_filter='all'
        self.save()
        if getattr(self,'filter_var',None) is not None and getattr(self,'_filter_labels',None):self.filter_var.set(self._filter_labels[0])
        self.root_text.set(self._root_caption());self.refresh()
        self._set_status(tr('catalog_opened',name=target.name))
        if err:messagebox.showwarning(tr('catalog_label'),str(err))

    def save_catalog_as(self):
        if self.busy:return
        path=filedialog.asksaveasfilename(parent=self,title=tr('dlg_save_catalog_title'),initialfile=self.catalog_path.name,defaultextension='.json',filetypes=[(tr('filetype_json'),'*.json')])
        if not path:return
        target=Path(path)
        try:
            payload=self._items_for_storage()
            write_json(target,payload);err=save_active_catalog(target)
        except cripto.VaultCancelled:return
        except Exception as exc:
            messagebox.showerror(tr('catalog_overwrite_title'),tr('catalog_save_error',exc=str(exc)));return
        self.catalog_path=target;self.root_text.set(self._root_caption())
        self._set_status(tr('catalog_saved',path=str(target)))
        if err:messagebox.showwarning(tr('catalog_label'),str(err))

    def check_updates(self,parent=None):
        if getattr(self,'_update_check_running',False):return
        self._update_check_running=True;self._update_check_parent=parent;self._update_check_result=None
        self.info.set(tr('update_checking_status'))
        def work():
            try:self._update_check_result={'data':services.latest_release()}
            except Exception as exc:self._update_check_result={'error':str(exc)}
        threading.Thread(target=work,daemon=True).start()
        self.after(120,self._poll_update_check)

    def _poll_update_check(self):
        try:
            if not self.winfo_exists():return
        except tk.TclError:return
        if getattr(self,'_update_check_result',None) is None:
            if getattr(self,'_update_check_running',False):self.after(150,self._poll_update_check)
            return
        result=self._update_check_result;self._update_check_result=None;self._update_check_running=False
        parent=getattr(self,'_update_check_parent',None)
        if parent is not None:
            try:
                if not parent.winfo_exists():parent=None
            except tk.TclError:parent=None
        parent=parent or self
        if 'error' in result:
            self.info.set(tr('update_title'))
            messagebox.showwarning(tr('update_title'),tr('update_error',exc=result['error']),parent=parent);return
        data=result.get('data') or {};tag=str(data.get('tag_name') or '')
        if not services.parse_version(tag):
            self.info.set(tr('update_title'))
            messagebox.showwarning(tr('update_title'),tr('update_error',exc='resposta inválida'),parent=parent);return
        if services.is_newer(tag,VERSION):
            notes=str(data.get('body') or '').strip() or tr('update_notes_empty')
            url=str(data.get('html_url') or 'https://github.com/Miguel156/Automate-Installation-Center/releases/latest')
            answer=messagebox.askyesno(tr('update_available_title'),tr('update_available_body',current=VERSION,latest=tag,notes=notes[:1800])+'\n\n'+tr('update_open_release'),parent=parent)
            if answer:self._open_url(url)
            self.info.set(tr('update_title')+': '+tag)
        else:
            messagebox.showinfo(tr('update_title'),tr('update_current',version=VERSION),parent=parent)
            self.info.set(tr('update_current',version=VERSION))

    def close(self):
        if self.busy:return messagebox.showinfo(tr('msg_processing_title'),tr('msg_processing'))
        if not self.save():
            if not messagebox.askyesno(tr('vault_title'),tr('vault_close_blocked')):
                return
        self.destroy()

if __name__=='__main__':
    if sys.platform!='win32':raise SystemExit('Esta versão é destinada ao Windows.')
    if '--self-test' in sys.argv:raise SystemExit(self_test())
    App().mainloop()
