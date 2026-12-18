"""Conteúdo do tutorial completo e do tour guiado da Central, em PT-BR e Inglês."""

TUTORIAL_SECTIONS = {
    "pt": [
        {
            "title": "O que a Central faz",
            "intro": "A Central de Instalação reúne instaladores e pacotes em um só catálogo e executa as tarefas que você escolher, na ordem da fila, com registro de cada passo. Tudo funciona localmente no seu Windows.",
            "bullets": [
                "Instalar programas a partir de arquivos EXE e MSI, com argumentos silenciosos e acompanhamento do resultado.",
                "Extrair pacotes ZIP, 7Z, RAR, TAR, GZ, BZ2 e XZ — inclusive arquivos protegidos por senha — usando o motor 7-Zip integrado.",
                "Extrair um pacote, localizar o executável portátil dentro dele e criar atalhos na Área de Trabalho e/ou no Menu Iniciar.",
                "Organizar o catálogo com nomes, descrições, ícones, ordem personalizada, backups, restauração e importação/exportação em JSON.",
                "A Central não baixa programas, não é antivírus e não executa nada ao apenas adicionar um arquivo: a fila só começa depois da sua confirmação.",
            ],
        },
        {
            "title": "Adicionar programas",
            "intro": "Clique em “+ Adicionar” para montar seu catálogo. Você escolhe os arquivos e revisa cada cadastro antes de salvar.",
            "bullets": [
                "São aceitos executáveis EXE, instaladores MSI e pacotes ZIP, 7Z, RAR, TAR, GZ, BZ2 e XZ. Você pode selecionar vários arquivos de uma vez.",
                "Para arquivos EXE, a configuração pode identificar o instalador e sugerir argumentos compatíveis com a biblioteca de perfis. Você revisa e confirma antes de aplicar; é uma sugestão, não uma garantia de compatibilidade.",
                "Arquivos MSI entram com instalação silenciosa por padrão. Você pode revisar os argumentos e escolher instalação silenciosa ou passiva; a Central já acrescenta o log detalhado.",
                "Arquivos compactados começam com a ação Extrair. Você pode trocar a ação, o destino, a senha e as demais opções na configuração.",
                "Use Adicionar pasta… em Mais opções → Catálogo para varrer uma pasta com vários instaladores. O resumo em lote mostra os perfis sugeridos e permite aplicar os compatíveis, revisar um por um ou configurar depois.",
                "Adicionar não instala nem executa nada. Se cancelar o cadastro de um arquivo, ele nem sequer entra no catálogo.",
            ],
        },
        {
            "title": "Conhecer e selecionar os cartões",
            "intro": "Cada programa aparece em um cartão com tudo o que você precisa para identificá-lo e escolher o que fazer.",
            "bullets": [
                "O cartão mostra o ícone personalizado ou o tipo do arquivo (EXE, MSI ou ZIP), o nome, a descrição e o status: Pronto, Processando… ou Erro.",
                "Marque a caixa à esquerda para incluir o item na próxima fila. “Selecionar todos” marca ou desmarca todos de uma vez e o contador mostra quantos estão selecionados.",
                "Clique no cartão para destacá-lo como item selecionado e liberar as ações de configuração, abertura de pasta e atalhos.",
                "A engrenagem (⚙), o duplo clique ou o botão Configurar abrem os ajustes do item.",
                "Clique com o botão direito em um cartão para abrir o menu de contexto: configurar programa, abrir pasta do item, abrir local do arquivo de origem, copiar caminho de origem, criar atalhos, mover para cima/baixo e remover.",
            ],
        },
        {
            "title": "Configurar cada item",
            "intro": "Na janela de configuração você controla exatamente como o programa será tratado. As opções disponíveis variam conforme o tipo do arquivo e a ação escolhida.",
            "bullets": [
                "Nome e Descrição: definem como o programa aparece no cartão.",
                "Arquivo de origem: caminho do instalador ou pacote. É possível trocar o arquivo e escolher um ícone personalizado em PNG ou JPG.",
                "Ação: Instalar executa o instalador; Extrair descompacta o conteúdo; Extrair e instalar descompacta e depois executa o instalador indicado na subpasta interna.",
                "Destino e subpasta interna: o destino é a pasta onde o conteúdo será extraído. Em “Extrair e instalar”, a subpasta interna indica a pasta relativa dentro do destino que contém o instalador.",
                "Argumentos: opções de linha de comando para EXE. Em MSI, são propriedades adicionais — a Central já acrescenta /quiet ou /passive, /norestart e o log; não repita essas opções.",
                "Modo silencioso: disponível para MSI. Desmarcado, o MSI é executado em modo passivo, com progresso na tela.",
                "Executável portátil, atalhos e ícone: em itens extraídos, indique o .exe relativo à pasta de destino para habilitar atalhos na Área de Trabalho e/ou no Menu Iniciar. O ícone personalizado também pode ser alterado aqui.",
                "Senha: usada para extrair pacotes protegidos. Ela fica salva em texto simples no catálogo local e nos backups — evite senhas críticas.",
                "Clique em Salvar (ou “Salvar e continuar” durante o cadastro) para aplicar. A configuração não executa o programa.",
            ],
        },
        {
            "title": "Executar a fila",
            "intro": "Com os itens marcados, a Central executa tudo em sequência e mostra o que está acontecendo em tempo real.",
            "bullets": [
                "Marque os programas desejados e clique em “Instalar selecionados”. Uma confirmação lista os itens e as ações antes de qualquer alteração no sistema.",
                "A fila processa um item por vez. A barra de progresso e o contador mostram o andamento; o log registra argumentos, extração, códigos de saída e criação de atalhos.",
                "“Parar após o item atual” interrompe a fila com segurança, sem matar o processo em andamento. “Abrir logs” mostra a pasta de registros.",
                "Ao final, cada cartão exibe o resultado. Em MSI, a Central interpreta códigos comuns e registra o log detalhado; em EXE, confirme se o programa foi instalado corretamente.",
                "Enquanto a fila está em andamento, as ações que poderiam conflitar com ela ficam desabilitadas, como adicionar, configurar, remover, importar ou alterar a raiz.",
            ],
        },
        {
            "title": "Mais opções, atalhos e barra de status",
            "intro": "As tarefas do dia a dia estão a um clique ou a uma tecla de distância.",
            "bullets": [
                "Mais opções → Catálogo: fazer backup manual, importar backup (mesclar ou substituir), restaurar o último backup automático, alterar a pasta raiz, abrir a pasta de dados do app e abrir a pasta de logs.",
                "Mais opções → Item selecionado: configurar programa, abrir pasta do item, criar atalhos e remover. Sem item selecionado ou durante a fila, as ações incompatíveis ficam desabilitadas.",
                "Mais opções → Ajuda: atalhos de teclado, Tutorial da Central (esta janela) e Sobre a Central e licenças.",
                "Atalhos: Ctrl+B faz backup, Ctrl+I importa, Ctrl+L abre os logs, Ctrl+E configura o item selecionado, Ctrl+F busca, Ctrl+Z desfaz a última remoção, Delete remove com confirmação, as setas navegam pelos cartões, Espaço marca/desmarca, Enter configura, Alt+M abre Mais opções e F1 mostra a ajuda.",
                "A barra de status confirma cada ação e pode oferecer ações rápidas, como Abrir pasta depois de salvar um backup ou Desfazer depois de remover um item.",
            ],
        },
        {
            "title": "Backups, restauração e desfazer",
            "intro": "O catálogo é protegido por cópias automáticas e por um desfazer imediato para remoções.",
            "bullets": [
                "Antes de remover, importar, alterar a pasta raiz ou restaurar, a Central cria automaticamente um backup do catálogo em %LOCALAPPDATA%\\CentralInstalacaoVisual\\backups.",
                "Até 20 backups automáticos são mantidos; os mais antigos são descartados. “Restaurar último backup automático…” volta ao mais recente e salva uma cópia do catálogo atual antes de substituí-lo.",
                "Depois de remover um item, use Desfazer na barra de status ou Ctrl+Z para devolvê-lo à posição original. O desfazer vale para a última remoção e é descartado ao mover, importar, alterar a raiz ou restaurar.",
                "Remover do catálogo não apaga o instalador de origem nem a pasta extraída.",
                "A importação aceita mesclar (adiciona novos itens pelo arquivo de origem) ou substituir todo o catálogo. Revise caminhos importados: eles podem não existir neste computador.",
            ],
        },
        {
            "title": "Pasta raiz, logs, aparência e segurança",
            "intro": "Ajustes finais para deixar a Central do seu jeito e usar com segurança.",
            "bullets": [
                "A pasta raiz padrão é C:\\Users\\<você>\\ProgramasExtraidos. Altere em Mais opções → Catálogo → Alterar pasta raiz. A Central pode atualizar os destinos cadastrados, mas não move arquivos nem corrige atalhos existentes.",
                "Idioma (PT/EN) e tema (Claro/Escuro) ficam no cabeçalho e são salvos para as próximas aberturas. A interface foi pensada para escalas de tela de até 250%.",
                "A pasta de dados do app (%LOCALAPPDATA%\\CentralInstalacaoVisual) guarda catálogo, preferências, ícones, logs, backups e a preferência do tutorial; ela não é enviada para a internet.",
                "Sobre → Copiar diagnóstico gera um resumo técnico sem senhas nem caminhos pessoais; use ao relatar problemas.",
                "Segurança: execute apenas arquivos de origem confiável. Senhas do catálogo e dos backups ficam em texto simples. O executável não é assinado digitalmente, então o Windows SmartScreen pode exibir um aviso.",
                "Para fechar, use o X da janela. Durante a fila, aguarde o item atual ou use Parar após o item atual antes de fechar.",
            ],
        },
        {
            "title": "Novidades da versão 1.3.0: interface Básica e Avançada",
            "intro": "A Central ganhou duas interfaces com uma chave seletora no cabeçalho. A Básica mostra só o essencial; a Avançada revela todas as ferramentas, filtros e informações.",
            "bullets": [
                "Interface Básica: cartões simplificados, apenas + Adicionar, Configurar e Mais opções, busca simples e barra de progresso. As funções principais continuam disponíveis e o menu Mais opções leva ao restante.",
                "Interface Avançada: filtros (Todos, Prontos, Erros, Selecionados, EXE/MSI, Compactados), ordenação, alternância entre Cartões e Lista compacta, caminho do catálogo, log visível e botões de Simular, Histórico e Backups.",
                "A escolha de interface, visão e ordenação fica salva. Em Configurar, a seção Avançado (senha, executável portátil, atalhos, ícone, subpasta interna) aparece atrás de “Mostrar opções avançadas” na Básica e já aberta na Avançada.",
                "Busca em tempo real por nome, descrição, origem ou perfil; Ctrl+F leva ao campo. Filtros e ordenação agem sobre a exibição e o contador mostra quantos itens estão visíveis. “Selecionar todos” marca os resultados filtrados.",
                "Pré-voo antes da fila: arquivo ausente, destino inválido, pouca espaço em disco, EXE sem argumentos e outros avisos aparecem antes de executar. O cartão também sinaliza origem ausente ou destino não configurado.",
                "Simular fila mostra os comandos EXE/MSI, destinos de extração e atalhos sem executar nada. O Histórico de execuções guarda data, duração, código de saída e log e permite reexecutar apenas as falhas.",
                "Visualizador de logs com busca, cópia e Salvar como; central de Backups automáticos com prévia, restauração individual e backup manual etiquetado; Kits salvos para marcar seleções com um clique e exportar/importar em JSON.",
                "Gerenciador de perfis (novo, editar, duplicar, restaurar, importar e exportar), relatório de execução em HTML/Markdown/JSON com hashes SHA-256, catálogos múltiplos com Abrir catálogo/Salvar como e verificação de atualizações pelo GitHub — esta nunca baixa nem instala nada automaticamente.",
            ],
        },
    ],
    "en": [
        {
            "title": "What Installation Center does",
            "intro": "Installation Center brings installers and packages together in one catalog and runs the tasks you choose, in queue order, recording every step. Everything works locally on your Windows PC.",
            "bullets": [
                "Install programs from EXE and MSI files, with silent arguments and result monitoring.",
                "Extract ZIP, 7Z, RAR, TAR, GZ, BZ2 and XZ packages — including password-protected files — using the built-in 7-Zip engine.",
                "Extract a package, locate the portable executable inside it and create Desktop and/or Start menu shortcuts.",
                "Organize the catalog with names, descriptions, icons, custom order, backups, restore and JSON import/export.",
                "Installation Center does not download programs, is not an antivirus and runs nothing just by adding a file: the queue only starts after your confirmation.",
            ],
        },
        {
            "title": "Add programs",
            "intro": "Click “+ Add” to build your catalog. You choose the files and review each entry before saving it.",
            "bullets": [
                "Accepted files are EXE executables, MSI installers and ZIP, 7Z, RAR, TAR, GZ, BZ2 and XZ packages. You can select several files at once.",
                "For EXE files, configuration can identify the installer and suggest arguments from the profiles library. You review and confirm before applying; it is a suggestion, not a compatibility guarantee.",
                "MSI files start with silent installation enabled. You can review the arguments and choose silent or passive installation; Installation Center adds the detailed log automatically.",
                "Archive files start with the Extract action. You can change the action, destination, password and other options in the configuration dialog.",
                "Use Add folder… in More options → Catalog to scan a folder with several installers. The batch summary shows suggested profiles and lets you apply compatible ones, review one by one or configure later.",
                "Adding does not install or run anything. If you cancel an entry, that file is not added to the catalog.",
            ],
        },
        {
            "title": "Know and select cards",
            "intro": "Each program appears on a card with everything you need to identify it and choose what to do.",
            "bullets": [
                "The card shows the custom icon or file type (EXE, MSI or ZIP), the name, the description and the status: Ready, Processing… or Error.",
                "Tick the box on the left to include the item in the next queue. “Select all” selects or clears everything at once, and the counter shows how many are selected.",
                "Click a card to highlight it as the selected item and unlock configuration, item-folder and shortcut actions.",
                "The gear icon (⚙), double-click or the Configure button open the item settings.",
                "Right-click a card to open the context menu: configure program, open item folder, show source file location, copy source path, create shortcuts, move up/down and remove.",
            ],
        },
        {
            "title": "Configure each item",
            "intro": "In the configuration window you control exactly how the program will be handled. Available options vary with the file type and the chosen action.",
            "bullets": [
                "Name and Description: define how the program appears on its card.",
                "Source file: path to the installer or package. You can change the file and pick a custom PNG or JPG icon.",
                "Action: Install runs the installer; Extract unpacks the content; Extract and install unpacks and then runs the installer located in the inner folder.",
                "Destination and inner folder: the destination is where the content is extracted. For “Extract and install”, the inner folder is the relative folder inside the destination that contains the installer.",
                "Arguments: command-line options for EXE. For MSI, these are extra properties — Installation Center already adds /quiet or /passive, /norestart and the log; do not repeat those options.",
                "Silent mode: available for MSI. When cleared, the MSI runs in passive mode with on-screen progress.",
                "Portable executable, shortcuts and icon: for extracted items, set the .exe path relative to the destination folder to enable Desktop and/or Start menu shortcuts. The custom icon can also be changed here.",
                "Password: used to extract protected packages. It is stored in plain text in the local catalog and backups — avoid critical passwords.",
                "Click Save (or “Save and continue” during registration) to apply. Saving the configuration does not run the program.",
            ],
        },
        {
            "title": "Run the queue",
            "intro": "With the items selected, Installation Center runs everything in sequence and shows what is happening in real time.",
            "bullets": [
                "Select the programs you want and click “Install Selected”. A confirmation lists the items and actions before anything changes on the system.",
                "The queue processes one item at a time. The progress bar and counter show the progress; the log records arguments, extraction, exit codes and shortcut creation.",
                "“Stop after current item” stops the queue safely without killing the running process. “Open logs” shows the logs folder.",
                "At the end, each card shows its result. For MSI, Installation Center interprets common codes and records the detailed log; for EXE, confirm that the program was installed correctly.",
                "While the queue is running, actions that could conflict with it are disabled, such as adding, configuring, removing, importing or changing the root folder.",
            ],
        },
        {
            "title": "More options, shortcuts and status bar",
            "intro": "Everyday tasks are one click or one key away.",
            "bullets": [
                "More options → Catalog: make a manual backup, import a backup (merge or replace), restore the latest automatic backup, change the root folder, open the app data folder and open the logs folder.",
                "More options → Selected item: configure program, open item folder, create shortcuts and remove. With no item selected or while the queue is running, unavailable actions are disabled.",
                "More options → Help: keyboard shortcuts, Installation Center tutorial (this window) and About Installation Center and licenses.",
                "Shortcuts: Ctrl+B backs up, Ctrl+I imports, Ctrl+L opens logs, Ctrl+E configures the selected item, Ctrl+F searches, Ctrl+Z undoes the last removal, Delete removes with confirmation, arrow keys move through cards, Space selects/unselects, Enter configures, Alt+M opens More options and F1 shows help.",
                "The status bar confirms every action and can offer quick actions such as Open folder after saving a backup or Undo after removing an item.",
            ],
        },
        {
            "title": "Backups, restore and undo",
            "intro": "The catalog is protected by automatic copies and an immediate undo for removals.",
            "bullets": [
                "Before removing, importing, changing the root folder or restoring, Installation Center automatically backs up the catalog under %LOCALAPPDATA%\\CentralInstalacaoVisual\\backups.",
                "Up to 20 automatic backups are kept; the oldest ones are discarded. “Restore latest automatic backup…” returns to the most recent one and saves a copy of the current catalog before replacing it.",
                "After removing an item, use Undo in the status bar or Ctrl+Z to put it back in its original position. Undo applies to the last removal and is cleared by moving, importing, changing the root or restoring.",
                "Removing from the catalog does not delete the source installer or the extracted folder.",
                "Importing accepts merge (adds new items by source file) or replace the whole catalog. Review imported paths: they may not exist on this computer.",
            ],
        },
        {
            "title": "Root folder, logs, appearance and safety",
            "intro": "Final settings to make Installation Center yours and use it safely.",
            "bullets": [
                "The default root folder is C:\\Users\\<you>\\ProgramasExtraidos. Change it in More options → Catalog → Change root folder. Installation Center can update registered destinations, but does not move files or fix existing shortcuts.",
                "Language (PT/EN) and theme (Light/Dark) are in the header and saved for the next launches. The interface is designed for display scaling up to 250%.",
                "The app data folder (%LOCALAPPDATA%\\CentralInstalacaoVisual) stores the catalog, preferences, icons, logs, backups and the tutorial preference; it is not uploaded to the internet.",
                "About → Copy diagnostics produces a technical summary without passwords or personal paths; use it when reporting problems.",
                "Safety: only run files from trusted sources. Catalog and backup passwords are stored in plain text. The executable is not digitally signed, so Windows SmartScreen may show a warning.",
                "To close, use the window X. While the queue is running, wait for the current item or use Stop after current item before closing.",
            ],
        },
        {
            "title": "What's new in version 1.3.0: Basic and Advanced interface",
            "intro": "Installation Center now has two interfaces with a selector in the header. Basic shows only the essentials; Advanced reveals every tool, filter and information panel.",
            "bullets": [
                "Basic interface: simplified cards, just + Add, Configure and More options, a simple search field and the progress bar. Core functions stay available, and the More options menu leads to the rest.",
                "Advanced interface: filters (All, Ready, Errors, Selected, EXE/MSI, Archives), sorting, Cards/Compact list view, catalog path, visible log and Simulate, History and Backups buttons.",
                "Your interface, view and sort choices are saved. In Configure, the Advanced section (password, portable executable, shortcuts, icon, inner folder) sits behind “Show advanced options” in Basic and is already open in Advanced.",
                "Live search by name, description, source or profile; Ctrl+F focuses the field. Filters and sorting affect the display and the counter shows how many items are visible. “Select all” marks the filtered results.",
                "Preflight before the queue: missing file, invalid destination, low disk space, EXE without arguments and other warnings appear before running. The card also flags a missing source or unconfigured destination.",
                "Simulate queue shows EXE/MSI commands, extraction destinations and shortcuts without running anything. Execution history stores date, duration, exit code and log, and Retry failures reruns only failed items.",
                "Log viewer with search, copy and Save as; Automatic backups center with preview, individual restore and labeled manual backup; Saved kits to mark selections with one click and export/import as JSON.",
                "Profile manager (new, edit, duplicate, restore, import and export), execution report in HTML/Markdown/JSON with SHA-256 hashes, multiple catalogs with Open catalog/Save as and GitHub update checking — it never downloads or installs anything automatically.",
            ],
        },
    ],
}

TOUR_STEPS = {
    "pt": [
        {
            "target": "catalog_area",
            "title": "Bem-vindo ao seu catálogo",
            "body": "Aqui ficam seus programas. Cada cartão mostra o tipo do arquivo, o nome, a descrição e o status. Marque a caixa para incluir o item na próxima fila; clique no cartão para selecioná-lo.",
        },
        {
            "target": "add",
            "title": "Adicione seus arquivos",
            "body": "Use “+ Adicionar” para incluir instaladores EXE/MSI e pacotes ZIP, 7Z, RAR, TAR, GZ, BZ2 ou XZ. O cadastro abre a configuração do item e nada é executado até você iniciar a fila.",
        },
        {
            "target": "configure",
            "title": "Selecione e configure",
            "body": "Com um cartão selecionado, use Configurar para ajustar nome, descrição, ação, destino, argumentos, senha, executável portátil, atalhos e ícone. A engrenagem, o duplo clique ou o botão direito também abrem essas opções.",
        },
        {
            "target": "run",
            "title": "Instale ou extraia",
            "body": "Depois de marcar os itens, clique em “Instalar selecionados”. A Central mostra uma confirmação, executa um item de cada vez e registra tudo no log. “Parar após o item atual” interrompe com segurança.",
        },
        {
            "target": "more",
            "title": "Mais opções por contexto",
            "body": "Este menu reúne as ações do catálogo (backup, importar, restaurar, adicionar pasta, pasta raiz, catálogos, dados e logs), do item selecionado e da Ajuda. Na interface Avançada aparece também o grupo Ferramentas com simulação, histórico, backups, kits, perfis, relatórios e atualizações. Clique com o botão direito em um cartão para abrir as ações rápidas do item.",
        },
        {
            "target": "statusbar",
            "title": "Backups, desfazer e status",
            "body": "A Central cria backups automáticos antes de remover, importar, alterar a raiz ou restaurar. A barra de status confirma as ações e oferece atalhos como Abrir pasta e Desfazer; Ctrl+Z desfaz a última remoção.",
        },
        {
            "target": "header",
            "title": "Temas, idioma e ajuda",
            "body": "Alterne a interface Básica/Avançada, o tema Claro/Escuro e o idioma PT/EN no topo quando quiser; as preferências são salvas. Pressione F1 para os atalhos, abra o Tutorial da Central em Mais opções → Ajuda e consulte Sobre para licenças, links, atualizações e diagnóstico. Bom proveito!",
        },
    ],
    "en": [
        {
            "target": "catalog_area",
            "title": "Welcome to your catalog",
            "body": "Your programs live here. Each card shows the file type, name, description and status. Tick the box to include the item in the next queue; click the card to select it.",
        },
        {
            "target": "add",
            "title": "Add your files",
            "body": "Use “+ Add” to include EXE/MSI installers and ZIP, 7Z, RAR, TAR, GZ, BZ2 or XZ packages. Entry opens the item configuration and nothing runs until you start the queue.",
        },
        {
            "target": "configure",
            "title": "Select and configure",
            "body": "With a card selected, use Configure to adjust name, description, action, destination, arguments, password, portable executable, shortcuts and icon. The gear icon, double-click or right-click also open these options.",
        },
        {
            "target": "run",
            "title": "Install or extract",
            "body": "After selecting the items, click “Install Selected”. Installation Center shows a confirmation, runs one item at a time and records everything in the log. “Stop after current item” stops safely.",
        },
        {
            "target": "more",
            "title": "Context-aware More options",
            "body": "This menu brings together catalog actions (backup, import, restore, add folder, root folder, catalogs, data and logs), selected item actions and Help. In Advanced interface a Tools group also appears with simulation, history, backups, kits, profiles, reports and updates. Right-click a card for quick item actions.",
        },
        {
            "target": "statusbar",
            "title": "Backups, undo and status",
            "body": "Installation Center creates automatic backups before removing, importing, changing the root or restoring. The status bar confirms actions and offers shortcuts such as Open folder and Undo; Ctrl+Z undoes the last removal.",
        },
        {
            "target": "header",
            "title": "Themes, language and help",
            "body": "Switch Basic/Advanced interface, Light/Dark theme and PT/EN language at the top whenever you want; preferences are saved. Press F1 for shortcuts, open the Installation Center tutorial from More options → Help and check About for licenses, links, updates and diagnostics. Enjoy!",
        },
    ],
}

# Conteúdo acrescentado à versão 1.3.1 no tutorial completo.
TUTORIAL_SECTIONS["pt"].append({
    "title": "Novidades da versão 1.3.1: tutorial Avançado, ícones e cofre",
    "intro": "A interface Avançada ganhou um tutorial próprio, os cartões passaram a mostrar os ícones reais dos aplicativos e as senhas dos compactados agora ficam protegidas por criptografia.",
    "bullets": [
        "Abra o tutorial dedicado em Mais opções → Ajuda → Tutorial da interface Avançada. Ele explica em detalhes todas as opções da interface Avançada — e também as opções Básicas que aparecem na configuração — e mantém a janela fixa, travada e acima da janela principal durante a leitura.",
        "Os cartões da interface Avançada mostram automaticamente o ícone do instalador EXE/MSI ou o ícone do executável portátil extraído. O ícone escolhido manualmente continua tendo prioridade, e quando não há ícone o selo EXE/MSI/ZIP permanece como fallback.",
        "As senhas dos compactados são criptografadas com AES-256-GCM e uma chave derivada por Argon2id a partir de uma senha mestra. O arquivo do catálogo e os backups não guardam mais a senha em texto simples; o cofre é desbloqueado por sessão e não há recuperação da senha mestra.",
        "Arquivos .msi continuam recebendo /quiet ou /passive, /norestart e o log detalhado automaticamente. Nada é executado durante a identificação, a simulação, o cadastro ou a extração de ícones.",
    ],
})
TUTORIAL_SECTIONS["en"].append({
    "title": "What's new in version 1.3.1: Advanced tutorial, icons and vault",
    "intro": "The Advanced interface has its own tutorial, cards now show the real application icons, and archive passwords are protected by encryption.",
    "bullets": [
        "Open the dedicated tutorial from More options → Help → Advanced interface tutorial. It explains every Advanced interface option in detail — plus the Basic options shown in configuration — and keeps the window fixed, locked and above the main window while reading.",
        "Advanced cards automatically show the icon of an EXE/MSI installer or the extracted portable executable. A manually chosen icon still takes priority, and when no icon is available the EXE/MSI/ZIP badge remains as fallback.",
        "Archive passwords are encrypted with AES-256-GCM and a key derived by Argon2id from a master password. The catalog file and backups no longer store the password in plain text; the vault unlocks per session and the master password cannot be recovered.",
        "MSI files still automatically receive /quiet or /passive, /norestart and the detailed log. Nothing runs during identification, simulation, registration or icon extraction.",
    ],
})

# Conteúdo acrescentado à versão 1.3.2 no tutorial completo.
TUTORIAL_SECTIONS["pt"].append({
    "title": "Novidades da versão 1.3.2: tour guiado fixo e travado",
    "intro": "O tour guiado, aberto tanto pelo tutorial completo quanto pelo tutorial da interface Avançada, agora mantém o cartão fixo e travado até você concluir ou sair do tutorial.",
    "bullets": [
        "O cartão do Tutorial guiado não pode ser arrastado nem redimensionado: posição, tamanho, foco no topo e bloqueio da janela principal são reaplicados continuamente, e qualquer tentativa de mover é revertida em milissegundos. O app reposiciona o cartão automaticamente a cada passo para não cobrir o controle explicado, mas o usuário não consegue movimentá-lo.",
        "A trava vale para os dois caminhos: o tour iniciado pelo Tutorial da Central e o tour iniciado pelo Tutorial da interface Avançada. Em ambos, a janela principal fica desabilitada e só é liberada ao concluir o último passo ou ao clicar em Sair do tutorial (também com Esc ou pelo X).",
        "Na interface Avançada, o cartão do tour continua destacando os novos controles e o menu Ferramentas; os destaques e o cartão permanecem sempre no topo enquanto a janela principal está bloqueada.",
        "O tutorial completo agora tem 11 seções por idioma; o tutorial dedicado da interface Avançada continua com 15 seções. Nenhuma configuração é alterada para ativar a trava: ela é aplicada automaticamente ao iniciar o tour.",
    ],
})
TUTORIAL_SECTIONS["en"].append({
    "title": "What's new in version 1.3.2: fixed and locked guided tour",
    "intro": "The guided tour opened from either the complete tutorial or the Advanced interface tutorial now keeps its card fixed and locked until you finish or exit the tutorial.",
    "bullets": [
        "The Guided tutorial card cannot be dragged or resized: position, size, topmost focus and main-window blocking are continuously reapplied, and any attempt to move it is reverted within milliseconds. The app automatically repositions the card at each step so it does not cover the highlighted control, but the user cannot move it.",
        "The lock applies to both paths: the tour started from the Installation Center tutorial and the tour started from the Advanced interface tutorial. In both, the main window is disabled and is released only when finishing the last step or clicking Exit tutorial (also with Esc or the close button).",
        "In the Advanced interface, the tour card keeps highlighting the new controls and the Tools menu; highlights and card remain on top while the main window is blocked.",
        "The complete tutorial now has 11 sections per language; the dedicated Advanced interface tutorial still has 15 sections. No setting is needed to enable the lock: it is applied automatically when the tour starts.",
    ],
})

# Conteúdo acrescentado à versão 1.3.3 no tutorial completo.
TUTORIAL_SECTIONS["pt"].append({
    "title": "Novidades da versão 1.3.3: caixas de destaque vermelhas e sem piscar",
    "intro": "As caixas de destaque que contornam o controle explicado durante o tour guiado agora são vermelhas e permanecem estáveis, sem piscar.",
    "bullets": [
        "As quatro bordas que formam a caixa de destaque ao redor do alvo do tour agora são vermelhas — #D32F2F no tema claro e #FF5252 no escuro —, com 4 px de espessura, para chamar mais a atenção do usuário.",
        "A piscação foi corrigida: a posição e o levantamento das caixas só são aplicados quando o alvo ou suas coordenadas mudam. Durante o mesmo passo, nenhum redraw ou lift é repetido a cada 120 ms, então as bordas ficam paradas e estáveis enquanto o tour aguarda sua ação.",
        "A correção vale para todos os passos e para os dois temas, tanto no tour iniciado pelo Tutorial da Central quanto no iniciado pelo Tutorial da interface Avançada. A trava do cartão e o bloqueio da janela principal continuam funcionando como na 1.3.2.",
        "O tutorial completo agora tem 12 seções por idioma; o tutorial dedicado da interface Avançada continua com 15 seções e também menciona as caixas de destaque vermelhas e estáveis.",
    ],
})
TUTORIAL_SECTIONS["en"].append({
    "title": "What's new in version 1.3.3: red, non-blinking highlight boxes",
    "intro": "The highlight boxes around the control explained during the guided tour are now red and remain stable, without blinking.",
    "bullets": [
        "The four borders forming the highlight box around the tour target are now red — #D32F2F in the light theme and #FF5252 in the dark theme — with 4 px thickness, to draw more attention from the user.",
        "The blinking is fixed: the highlight position and stacking are only applied when the target or its coordinates change. During the same step, no redraw or lift is repeated every 120 ms, so the borders stay still and stable while the tour waits for your action.",
        "The fix applies to every step and both themes, in tours started from the Installation Center tutorial and from the Advanced interface tutorial. The card lock and main-window blocking still work as in 1.3.2.",
        "The complete tutorial now has 12 sections per language; the dedicated Advanced interface tutorial still has 15 sections and also mentions the red, stable highlight boxes.",
    ],
})

ADVANCED_TUTORIAL_SECTIONS = {
    "pt": [
        {
            "title": "Bem-vindo à interface Avançada",
            "intro": "A interface Avançada revela todas as ferramentas da Central para quem quer controle total do catálogo, da fila e dos registros.",
            "bullets": [
                "No canto superior direito, o seletor Interface alterna entre Básica e Avançada. A escolha fica salva em interface.json e pode ser trocada a qualquer momento; durante a fila, alterne com calma após o término.",
                "A Básica mantém o essencial: cartões simplificados, + Adicionar, Configurar, Mais opções, busca simples, progresso e status. O log fica oculto.",
                "A Avançada exibe cartões completos (descrição, selo de perfil, ícone do aplicativo e alertas), a linha com a pasta raiz e o catálogo ativo, filtros, ordenação, lista compacta, log visível e botões Pasta do item, Pasta raiz, Simular fila, Histórico e Backups.",
                "O menu Mais opções → Ferramentas só aparece na Avançada e reúne simulação, histórico, backups, visualizador de logs, kits, gerenciador de perfis, exportação de relatório e verificação de atualizações.",
                "A Central lembra interface, visão e ordenação escolhidas nas próximas aberturas; idioma e tema continuam independentes.",
            ],
        },
        {
            "title": "Barra de ações e menu Ferramentas",
            "intro": "As tarefas mais frequentes ficam na barra logo abaixo do cabeçalho; as ações de contexto ficam em Mais opções.",
            "bullets": [
                "+ Adicionar abre arquivos EXE, MSI, ZIP, 7Z, RAR, TAR, GZ, BZ2 e XZ, um ou vários de uma vez. Configurar abre o editor do cartão ativo (também por Ctrl+E, Enter, duplo clique ou engrenagem).",
                "Pasta do item abre o destino do programa selecionado; Pasta raiz abre a pasta raiz de extração. Sem seleção ou durante a fila, ações incompatíveis ficam desabilitadas.",
                "Simular fila mostra o que seria executado sem instalar nem extrair nada. Histórico abre os registros de execução e Backups abre a central de backups automáticos e manuais.",
                "Mais opções organiza Catálogo (backup manual, importar, restaurar último backup, adicionar pasta, alterar raiz, abrir dados e logs, abrir/salvar catálogo como, exportar relatório conforme o contexto), Item selecionado (configurar, abrir pasta, atalhos, remover), Ferramentas e Ajuda.",
                "O botão direito em um cartão abre o menu rápido: configurar, abrir pasta do item, abrir local do arquivo de origem, copiar caminho de origem, criar atalhos, mover para cima/baixo (na ordem manual) e remover.",
            ],
        },
        {
            "title": "Busca, filtros e ordenação",
            "intro": "A busca e os filtros mudam apenas o que está visível, sem apagar nem alterar o catálogo.",
            "bullets": [
                "Digite na busca para filtrar em tempo real por nome, descrição, origem, perfil, status, tipo e ação; Ctrl+F foca o campo e Esc limpa a busca.",
                "Os filtros combinam: Todos, Prontos (sem erro nem processamento), Erros, Selecionados, EXE/MSI e Compactados. O contador ao lado de Selecionar todos mostra quantos itens estão sendo exibidos.",
                "A ordenação muda só a exibição: Padrão (manual), Nome (A–Z), Status (erros primeiro) e Tipo (por extensão e depois nome). A visão em Lista compacta deixou a ordenação mais legível.",
                "Selecionar todos marca ou desmarca os itens exibidos; Selecionar filtrados marca de uma vez todos os resultados que atendem à busca e aos filtros atuais. Use Limpar busca e filtros quando não houver resultados.",
                "Filtros, visão e ordenação não interferem na ordem real usada pela fila quando a ordenação está no modo manual.",
            ],
        },
        {
            "title": "Cartões completos, ícones automáticos e lista compacta",
            "intro": "Cada cartão avançado resume a identidade, o estado e a configuração do programa.",
            "bullets": [
                "Nome, descrição, tipo (EXE, MSI ou compactado), status (Pronto, Processando… ou Erro), selo Perfil: nome quando reconhecido e alertas de origem ausente ou destino não configurado aparecem no cartão.",
                "O ícone do aplicativo é extraído automaticamente: para um EXE ou MSI, do próprio instalador; para um item extraído com executável portátil existente, do .exe indicado. O PNG extraído fica em cache na pasta icones e não altera o arquivo original.",
                "Se você escolher um ícone personalizado PNG/JPG na configuração, ele tem prioridade. Se não houver ícone extraível, o cartão mantém o selo EXE/MSI/ZIP como fallback — nenhum arquivo é executado para ler o ícone.",
                "Clique para destacar o cartão; a caixa à esquerda marca a inclusão na próxima fila. A engrenagem, o duplo clique ou Enter abrem a configuração.",
                "A visão Lista compacta (seletor Visão) troca os cartões por linhas densas com caixa de seleção, tipo, nome, status e engrenagem — útil para catálogos grandes. O modo é salvo junto com a interface.",
            ],
        },
        {
            "title": "Configuração: opções Básicas e opções Avançadas",
            "intro": "O editor de configuração é o mesmo nas duas interfaces, mas na Avançada as opções avançadas já começam abertas.",
            "bullets": [
                "Opções Básicas (sempre visíveis): Nome, Descrição, Arquivo de origem (com Escolher), Ação (Instalar, Extrair ou Extrair e instalar), Destino da extração (com Escolher), Argumentos de instalação do EXE ou propriedades adicionais do MSI, opção MSI silencioso (quando é MSI) e o botão Identificar / sugerir argumentos.",
                "Opções Avançadas (atrás de Mostrar opções avançadas na Básica e já abertas na Avançada): Instalador interno relativo, Executável portable relativo (com Escolher EXE), Senha do compactado (com Mostrar), Ícone PNG/JPG (Escolher/Limpar), Criar atalho na área de trabalho e Adicionar à lista do Iniciar.",
                "O executável portátil é relativo à pasta de destino. Ele é obrigatório para habilitar atalhos em ações de extração; atalhos não podem ser criados na ação Instalar.",
                "Na ação Extrair e instalar, a subpasta interna indica o instalador interno relativo ao destino; a Central extrai e depois executa esse arquivo. O destino é o local de extração, não o diretório de instalação do EXE/MSI.",
                "A Senha é usada para extrair compactados protegidos. Ela agora é criptografada pelo cofre ao salvar; por isso a primeira senha exige criar a senha mestra, e itens já criptografados pedem desbloqueio ao editar ou executar. A senha nunca aparece no log, na simulação ou no relatório.",
                "Salvar aplica a configuração e atualiza o cartão; a configuração não executa o instalador. O botão Limpar remove o ícone personalizado e permite que o ícone automático volte a aparecer.",
            ],
        },
        {
            "title": "Perfis de instalador e gerenciador de perfis",
            "intro": "Os perfis sugerem argumentos para instaladores conhecidos; a decisão final é sempre sua.",
            "bullets": [
                "Identificar / sugerir argumentos consulta metadados e assinatura digital localmente, sem executar o instalador. O resultado mostra perfil, arquivo, argumentos, compatibilidade de nome, metadados, assinatura e divergências.",
                "Quando há mais de um perfil possível, escolha um para revisar ou continue manualmente. Se a compatibilidade não for total, o app pergunta antes de aplicar. Perfis sem comando confirmado apenas deixam os argumentos manuais.",
                "Na interface Avançada, um cartão reconhecido exibe o selo Perfil: nome. Editar o perfil depois não altera automaticamente itens antigos; use Identificar novamente no editor do item.",
                "O Gerenciador de perfis (Ferramentas → Perfis) permite Novo perfil, Editar, Duplicar, Excluir, Restaurar padrão, Importar e Exportar. Perfis personalizados ficam em perfis_instalacao_personalizados.json e nunca sobrescrevem diretamente a biblioteca padrão sem uma cópia personalizada.",
                "Criar/editar valida ID, regex de nome, produto, fabricante e argumentos. Importar arquivos JSON de perfis e exportar a biblioteca efetiva ajuda a compartilhar ajustes entre máquinas.",
            ],
        },
        {
            "title": "Adicionar pasta e cadastro em lote",
            "intro": "Você pode reunir vários arquivos sem cadastrar um por um.",
            "bullets": [
                "Mais opções → Catálogo → Adicionar pasta com instaladores… varre a pasta escolhida (inclusive subpastas) e encontra EXE, MSI, ZIP, 7Z, RAR, TAR, GZ, BZ2 e XZ.",
                "Para vários arquivos, a janela de resumo mostra arquivo, tipo, perfil sugerido e ação padrão. Nada é executado nessa etapa.",
                "Marque Aplicar argumentos dos perfis sugeridos para que itens reconhecidos com argumentos recebam o perfil automaticamente. As escolhas principais são Adicionar todos, Revisar um por um e Configurar depois.",
                "Revisar um por um abre o editor de cada item em sequência; cancelar um editor remove aquele item ainda não confirmado. Configurar depois cadastra com valores padrão (sem aplicar perfis) para você revisar mais tarde.",
                "Arquivos de extensão não suportada são avisados individualmente e não entram. Para um único arquivo, o editor abre direto.",
            ],
        },
        {
            "title": "Pré-voo e execução da fila",
            "intro": "A fila só começa depois de verificar o que falta e receber sua confirmação.",
            "bullets": [
                "Antes de executar, o pré-voo confere: origem ausente, formato não suportado, ação inválida, destino obrigatório para extrações, destino em unidade inacessível, subpasta interna inválida e atalhos sem executável portátil válido. Esses erros bloqueiam a fila.",
                "Avisos pedem sua decisão mas permitem continuar: destino já existente, pouco espaço livre, EXE sem argumentos silenciosos (pode abrir o assistente do fabricante) e outros alertas. O resumo lista os itens e ações.",
                "Ao confirmar, a fila processa um item por vez. A barra de progresso e o contador mostram o avanço; o log registra extração, início, códigos de saída, criação de atalhos e falhas.",
                "Parar após o item atual interrompe com segurança entre itens; não mata o processo em andamento. Durante a fila, adicionar, configurar, remover, importar, alterar a raiz, kits, backups e histórico ficam desabilitados quando poderiam conflitar.",
                "Em extrações, a senha é usada apenas no motor 7-Zip e não é gravada no log; em MSI, o app acrescenta /quiet ou /passive, /norestart e o caminho do log detalhado.",
            ],
        },
        {
            "title": "Histórico, reexecutar falhas e relatório exportável",
            "intro": "O histórico guarda o resultado de cada item executado para você auditar e repetir apenas o que falhou.",
            "bullets": [
                "O Histórico (botão na barra ou Ferramentas) mostra data/hora, item, ação, resultado, duração, código de saída e nome do log; use o filtro Todos, Sucessos ou Erros e selecione um registro para Abrir log, Copiar detalhes ou Exportar relatório.",
                "Reexecutar falhas marca apenas os itens com erro do último lote (ou dos lotes recentes) que ainda existem no catálogo e inicia a fila. Ao terminar uma fila com falhas, a barra de status também oferece esse atalho.",
                "Limpar histórico remove os registros de execução, mas não apaga o catálogo, os logs, os backups nem os kits.",
                "Exportar relatório gera HTML, Markdown ou JSON a partir de todo o histórico: resumo (total, sucessos, sucessos com aviso, erros), data, item, ação, resultado, duração, código de saída, origem, log, mensagem e SHA-256 dos arquivos de origem que ainda existem.",
                "O relatório pode conter caminhos locais e nomes de arquivos; compartilhe apenas com quem deve vê-lo. Senhas nunca entram no relatório.",
            ],
        },
        {
            "title": "Simulação da fila e visualizador de logs",
            "intro": "Confira os comandos antes de executar e leia os logs sem sair da Central.",
            "bullets": [
                "Simular fila (barra Avançada ou Ferramentas) percorre os itens marcados e mostra: para EXE, o comando com os argumentos; para MSI, msiexec.exe com /quiet ou /passive, /norestart, log e propriedades extras; para extração, origem e destino; para Extrair e instalar, o executável interno; e os atalhos que seriam criados.",
                "Senhas aparecem só como “senha configurada — ocultada”. A prévia também é registrada no log com o aviso de que nada foi executado.",
                "O Visualizador de logs abre o último log ou o log de um registro do histórico, com busca e Próxima ocorrência, Copiar tudo, Salvar como… e Abrir pasta. Também pode ser aberto por Ferramentas → Visualizador de logs.",
                "O log é a fonte detalhada para diagnosticar MSI (códigos 1603, 1618, 1619, 1638 e 3010/1641) e EXE (código de saída depende do fabricante). Em EXE, confirme o sucesso na interface do programa e no log.",
            ],
        },
        {
            "title": "Central de backups automáticos e manuais",
            "intro": "Os backups protegem o catálogo contra erros e agora também ficam protegidos pelo cofre de senhas.",
            "bullets": [
                "Antes de remover, importar, alterar a pasta raiz ou restaurar, a Central cria automaticamente um backup em %LOCALAPPDATA%\\CentralInstalacaoVisual\\backups e mantém no máximo 20 backups automáticos rotativos.",
                "Backups (barra Avançada ou Ferramentas → Backups automáticos) lista data/hora, motivo (Antes de remover/importar/alterar raiz/restaurar, etc.), quantidade de itens, arquivo e prévia dos nomes selecionados.",
                "Restaurar selecionado pede confirmação, cria primeiro um backup antes-restauracao e substitui o catálogo ativo pelo backup escolhido. O botão rápido Continuar usa o Restaurar último backup em Mais opções → Catálogo.",
                "Criar backup manual etiquetado salva uma cópia com sua etiqueta (ex.: “antes do Windows”) na mesma pasta; manuais etiquetados não entram na rotação dos 20 automáticos.",
                "As senhas gravadas nesses backups são tokens AES-256-GCM. Ao criar o cofre, backups antigos que ainda tinham senhas em texto simples são migrados automaticamente para texto cifrado.",
            ],
        },
        {
            "title": "Kits salvos",
            "intro": "Kits são seleções reutilizáveis para marcar vários programas de uma só vez.",
            "bullets": [
                "Marque os programas desejados no catálogo e use Ferramentas → Kits → Salvar seleção como kit…, dando um nome como Kit Escritório ou Kit Desenvolvimento.",
                "Aplicar kit marca apenas os itens cujo caminho de origem está salvo no kit; itens do kit que não existem no catálogo atual são informados. A seleção anterior é substituída pela do kit.",
                "Você pode Renomear, Excluir, Exportar kits para JSON e Importar kits de um JSON; importações mesclam pelo nome ignorando diferenças de maiúsculas/minúsculas.",
                "Kits ficam em kits.json e não executam nada, não guardam senhas e não incluem os arquivos em si — apenas os caminhos de origem.",
            ],
        },
        {
            "title": "Catálogos múltiplos e verificação de atualizações",
            "intro": "Separe conjuntos de programas e mantenha a Central atualizada com segurança.",
            "bullets": [
                "Na interface Avançada, Mais opções → Catálogo traz Abrir catálogo…, Salvar catálogo como… e Abrir pasta de dados. O catálogo padrão é catalogo.json; o arquivo ativo é lembrado em catalogo_ativo.json.",
                "Abrir catálogo valida o JSON e o cofre antes de trocar o catálogo; o atual é salvo primeiro. Salvar catálogo como grava uma cópia com as senhas cifradas e passa a usá-la como ativa.",
                "Importar backup (Ctrl+I) mescla itens por origem ou substitui o catálogo, após confirmar; Restaurar último backup automático usa o backup mais recente. Revise caminhos importados, pois podem não existir neste computador.",
                "Verificar atualizações fica em Sobre e em Ferramentas → Verificar atualizações. O app consulta a release mais recente do GitHub, compara as versões e mostra as notas com botão para abrir a página no navegador; se estiver offline, avisa e continua funcionando.",
                "A verificação nunca baixa nem instala arquivos automaticamente. O diagnóstico em Sobre → Copiar diagnóstico não inclui senhas nem caminhos pessoais.",
            ],
        },
        {
            "title": "Cofre de senhas AES-256-GCM + Argon2id",
            "intro": "As senhas de extração saíram do texto simples: agora são protegidas por criptografia autenticada e uma chave derivada por Argon2id.",
            "bullets": [
                "Quando você salva a primeira senha (ou atualiza uma instalação antiga com senhas em texto simples), a Central pede para criar uma senha mestra com pelo menos 8 caracteres. Use uma frase longa e única. A senha mestra não é armazenada.",
                "A chave de 256 bits é derivada por Argon2id (64 MiB, 3 iterações, 4 fluxos, sal aleatório) e cada senha é selada com AES-256-GCM com nonce aleatório de 96 bits e dado associado próprio. Alterações no texto cifrado são detectadas.",
                "O arquivo cofre_senhas.json guarda apenas sal, parâmetros e verificador — nunca a senha mestra nem a chave. A chave fica somente na memória durante a sessão e é descartada ao fechar a Central.",
                "O catálogo (catalogo.json e outros) e os backups gravam tokens enc:v1:… no campo password. Ao abrir com senhas cifradas, a Central pede a senha mestra uma vez; ao executar ou editar um item com senha, o desbloqueio é solicitado.",
                "Não há recuperação da senha mestra: se esquecê-la, as senhas salvas não poderão ser descriptografadas. A senha mestra não aparece em logs, relatórios, simulação, diagnóstico ou kits. Se precisar trocar de computador, leve o arquivo cofre_senhas.json junto com o catálogo/backups e lembre-se da senha mestra.",
                "Em uso, a senha descriptografada existe na memória do processo durante a execução, como qualquer senha digitada; o cofre protege os arquivos em repouso contra leitura casual ou cópia dos JSON, não contra malware rodando com sua conta enquanto o app está desbloqueado.",
            ],
        },
        {
            "title": "Atalhos, acessibilidade, aparência e Ajuda",
            "intro": "A interface Avançada também foi pensada para uso rápido pelo teclado e leitura confortável.",
            "bullets": [
                "Atalhos: Ctrl+F busca; setas navegam pelos cartões exibidos; Espaço marca/desmarca o cartão ativo; Enter configura o cartão ativo; Ctrl+E configura o selecionado; Ctrl+B backup manual; Ctrl+I importar; Ctrl+L abre logs; Ctrl+Z desfaz a última remoção; Delete remove; Alt+M abre Mais opções; F1 abre Ajuda.",
                "Os atalhos são ignorados quando o foco está em campos de texto ou diálogos. Controles principais têm foco visível e tooltips.",
                "No cabeçalho, os seletores alternam idioma PT/EN, tema Claro/Escuro e interface Básica/Avançada; as preferências são salvas em idioma.json, tema.json e interface.json.",
                "Mais opções → Ajuda tem Atalhos de teclado (F1), Tutorial da Central (guia completo), Tutorial da interface Avançada (este guia dedicado) e Sobre a Central e licenças.",
                "Durante a leitura do tutorial, a janela fica fixa, não pode ser redimensionada, permanece acima da janela principal e bloqueia a interação com o app até você fechar (Esc, X ou botões). O tour guiado também trava o cartão: ele não pode ser arrastado nem redimensionado, os destaques e o cartão ficam sempre no topo e a janela principal só é liberada ao concluir ou clicar em Sair do tutorial. As caixas de destaque ao redor do alvo são vermelhas e só são redesenhadas quando o alvo muda, evitando piscações.",
            ],
        },
    ],
    "en": [
        {
            "title": "Welcome to the Advanced interface",
            "intro": "The Advanced interface reveals every Installation Center tool for users who want full control over the catalog, queue and records.",
            "bullets": [
                "In the upper-right corner, the Interface selector switches between Basic and Advanced. The choice is saved in interface.json and can be changed anytime; wait for the queue to finish before switching.",
                "Basic keeps the essentials: simplified cards, + Add, Configure, More options, simple search, progress and status. The log is hidden.",
                "Advanced shows full cards (description, profile badge, application icon and alerts), the root/active catalog line, filters, sorting, compact list, visible log and Item folder, Root folder, Simulate queue, History and Backups buttons.",
                "More options → Tools appears only in Advanced and gathers simulation, history, backups, log viewer, kits, profile manager, report export and update checking.",
                "Installation Center remembers the interface, view and sort choices on the next launch; language and theme remain independent.",
            ],
        },
        {
            "title": "Action bar and Tools menu",
            "intro": "Frequent tasks live in the bar just below the header; contextual actions live in More options.",
            "bullets": [
                "+ Add opens EXE, MSI, ZIP, 7Z, RAR, TAR, GZ, BZ2 and XZ files, one or several at once. Configure opens the active card editor (also Ctrl+E, Enter, double-click or the gear).",
                "Item folder opens the selected program destination; Root folder opens the extraction root. Without a selection or during the queue, incompatible actions are disabled.",
                "Simulate queue shows what would run without installing or extracting anything. History opens execution records and Backups opens the automatic and manual backups center.",
                "More options organizes Catalog (manual backup, import, restore latest backup, add folder, change root, open data and logs, open/save catalog as, export report where available), Selected item (configure, open folder, shortcuts, remove), Tools and Help.",
                "Right-click a card for the quick menu: configure, open item folder, show source file location, copy source path, create shortcuts, move up/down (in manual order) and remove.",
            ],
        },
        {
            "title": "Search, filters and sorting",
            "intro": "Search and filters only change what is visible; they never delete or modify the catalog.",
            "bullets": [
                "Type in search to filter live by name, description, source, profile, status, type and action; Ctrl+F focuses the field and Esc clears the search.",
                "Filters combine: All, Ready (not error or processing), Errors, Selected, EXE/MSI and Archives. The counter beside Select all shows how many items are displayed.",
                "Sorting changes only the display: Default (manual), Name (A–Z), Status (errors first) and Type (extension then name). Compact list view makes sorting easier to scan.",
                "Select all marks or clears displayed items; Select filtered marks at once every result matching the current search and filters. Use Clear search and filters when no results appear.",
                "Filters, view and sorting do not interfere with the actual queue order when sorting is in manual mode.",
            ],
        },
        {
            "title": "Full cards, automatic icons and compact list",
            "intro": "Each Advanced card summarizes the program identity, state and configuration.",
            "bullets": [
                "Name, description, type (EXE, MSI or archive), status (Ready, Processing… or Error), Profile: name badge when recognized, and missing source or unconfigured destination alerts appear on the card.",
                "The application icon is extracted automatically: for an EXE or MSI, from the installer itself; for an extracted item with an existing portable executable, from the indicated .exe. The extracted PNG is cached in the icones folder and the original file is never changed.",
                "If you choose a custom PNG/JPG icon in configuration, it takes priority. If no icon can be extracted, the card keeps the EXE/MSI/ZIP badge as fallback — no file is executed to read the icon.",
                "Click to highlight the card; the checkbox on the left includes it in the next queue. The gear, double-click or Enter opens configuration.",
                "Compact list view (View selector) swaps cards for dense rows with checkbox, type, name, status and gear — useful for large catalogs. The mode is saved with the interface.",
            ],
        },
        {
            "title": "Configuration: Basic options and Advanced options",
            "intro": "The configuration editor is the same in both interfaces, but in Advanced the advanced options start open.",
            "bullets": [
                "Basic options (always visible): Name, Description, Source file (with Choose), Action (Install, Extract or Extract and install), Destination folder (with Choose), EXE install arguments or additional MSI properties, MSI silent option (when it is an MSI) and Identify / suggest arguments.",
                "Advanced options (behind Show advanced options in Basic and already open in Advanced): relative Inner installer, relative Portable executable (with Choose EXE), archive Password (with Show), PNG/JPG Icon (Choose/Clear), Create Desktop shortcut and Add to Start menu list.",
                "The portable executable is relative to the destination folder. It is required to enable shortcuts in extraction actions; shortcuts cannot be created with the Install action.",
                "In Extract and install, the inner folder points to the installer relative to the destination; Installation Center extracts and then runs that file. The destination is the extraction location, not the EXE/MSI installation directory.",
                "Password is used to extract protected archives. It is now encrypted by the vault when saved; the first password requires creating a master password, and already encrypted items ask for unlock when editing or running. The password never appears in logs, simulation or reports.",
                "Save applies configuration and refreshes the card; configuration does not run the installer. Clear removes the custom icon so the automatic icon can appear again.",
            ],
        },
        {
            "title": "Installer profiles and profile manager",
            "intro": "Profiles suggest arguments for known installers; the final decision is always yours.",
            "bullets": [
                "Identify / suggest arguments checks local metadata and digital signature without running the installer. The result shows profile, file, arguments, name match, metadata, signature and conflicts.",
                "When more than one profile is possible, choose one to review or continue manually. If compatibility is not total, the app asks before applying. Profiles without a confirmed command leave arguments manual.",
                "In the Advanced interface a recognized card shows a Profile: name badge. Editing the profile later does not automatically change old items; use Identify again in the item editor.",
                "The Profile manager (Tools → Profiles) supports New profile, Edit, Duplicate, Delete, Restore default, Import and Export. Custom profiles live in perfis_instalacao_personalizados.json and never overwrite the built-in library without a customized copy.",
                "Create/edit validates ID, name, product and publisher regex patterns and arguments. Import JSON profile files and export the effective library to share adjustments between machines.",
            ],
        },
        {
            "title": "Add folder and batch registration",
            "intro": "You can gather several files without registering them one by one.",
            "bullets": [
                "More options → Catalog → Add folder with installers… scans the chosen folder (including subfolders) and finds EXE, MSI, ZIP, 7Z, RAR, TAR, GZ, BZ2 and XZ.",
                "For multiple files, a summary dialog shows file, type, suggested profile and default action. Nothing runs in this step.",
                "Tick Apply suggested profile arguments to let recognized items receive their suggested profile. The main choices are Add all, Review one by one and Configure later.",
                "Review one by one opens the editor for each item in sequence; canceling an editor removes that unconfirmed item. Configure later registers default values (without applying profiles) for you to review later.",
                "Unsupported extensions are reported individually and skipped. For a single file, the editor opens directly.",
            ],
        },
        {
            "title": "Preflight and running the queue",
            "intro": "The queue starts only after checking what is missing and receiving your confirmation.",
            "bullets": [
                "Before running, preflight checks: missing source, unsupported format, invalid action, required destination for extraction, destination on an inaccessible drive, invalid inner folder and shortcuts without a valid portable executable. These errors block the queue.",
                "Warnings ask for your decision but allow continuing: existing destination, low free space, EXE without silent arguments (may open the vendor wizard) and other alerts. The summary lists items and actions.",
                "After confirmation, the queue processes one item at a time. The progress bar and counter show progress; the log records extraction, start, exit codes, shortcut creation and failures.",
                "Stop after current item interrupts safely between items; it does not kill the running process. During the queue, adding, configuring, removing, importing, changing root, kits, backups and history are disabled when they could conflict.",
                "For extractions, the password is used only by the 7-Zip engine and is not written to the log; for MSI, the app adds /quiet or /passive, /norestart and the detailed log path.",
            ],
        },
        {
            "title": "History, retry failures and exportable report",
            "intro": "History stores the result of every executed item so you can audit and repeat only what failed.",
            "bullets": [
                "History (toolbar button or Tools) shows date/time, item, action, result, duration, exit code and log name; use the All, Successes or Errors filter and select a record for Open log, Copy details or Export report.",
                "Retry failures marks only failed items from the last batch (or recent batches) that still exist in the catalog and starts the queue. When a queue finishes with failures, the status bar also offers this shortcut.",
                "Clear history removes execution records but does not delete the catalog, logs, backups or kits.",
                "Export report generates HTML, Markdown or JSON from all history: summary (total, successes, successes with warning, errors), date, item, action, result, duration, exit code, source, log, message and SHA-256 of source files that still exist.",
                "Reports may contain local paths and file names; share them only with the right people. Passwords never enter reports.",
            ],
        },
        {
            "title": "Queue simulation and log viewer",
            "intro": "Check commands before running and read logs without leaving Installation Center.",
            "bullets": [
                "Simulate queue (Advanced toolbar or Tools) walks selected items and shows: EXE command with arguments; MSI via msiexec.exe with /quiet or /passive, /norestart, log and extra properties; extraction source and destination; Extract and install inner executable; and shortcuts that would be created.",
                "Passwords appear only as “password set — hidden”. The preview is also written to the log with a notice that nothing was executed.",
                "Log viewer opens the latest log or the log of a history record, with search and Next match, Copy all, Save as… and Open folder. It can also be opened from Tools → Log viewer.",
                "The log is the detailed source to diagnose MSI (codes 1603, 1618, 1619, 1638, 3010/1641) and EXE (exit code depends on the vendor). For EXE, confirm success in the program UI and in the log.",
            ],
        },
        {
            "title": "Automatic and manual backups center",
            "intro": "Backups protect the catalog against mistakes and are now protected by the password vault too.",
            "bullets": [
                "Before removing, importing, changing the root folder or restoring, Installation Center creates an automatic backup under %LOCALAPPDATA%\\CentralInstalacaoVisual\\backups and keeps at most 20 rotating automatic backups.",
                "Backups (Advanced toolbar or Tools → Automatic backups) lists date/time, reason (Before removal/import/root change/restore, etc.), item count, file and a preview of the selected names.",
                "Restore selected asks for confirmation, first creates a before-restore backup and replaces the active catalog with the chosen backup. The quick Continue button uses Restore latest backup in More options → Catalog.",
                "Create labeled manual backup saves a copy with your label (e.g. “before Windows”) in the same folder; labeled manual backups are not removed by the 20 automatic rotation.",
                "Passwords written in those backups are AES-256-GCM tokens. When you create the vault, older backups that still had plain-text passwords are automatically migrated to ciphertext.",
            ],
        },
        {
            "title": "Saved kits",
            "intro": "Kits are reusable selections that mark several programs at once.",
            "bullets": [
                "Select the desired programs in the catalog and use Tools → Kits → Save selection as kit…, giving a name such as Office Kit or Dev Kit.",
                "Apply kit marks only items whose source path is stored in the kit; kit items missing from the current catalog are reported. The previous selection is replaced by the kit selection.",
                "You can Rename, Delete, Export kits to JSON and Import kits from JSON; imports merge by name case-insensitively.",
                "Kits live in kits.json and never execute anything, store no passwords and do not include the files themselves — only source paths.",
            ],
        },
        {
            "title": "Multiple catalogs and update checking",
            "intro": "Separate program sets and keep Installation Center current safely.",
            "bullets": [
                "In the Advanced interface, More options → Catalog brings Open catalog…, Save catalog as… and Open data folder. The default catalog is catalogo.json; the active file is remembered in catalogo_ativo.json.",
                "Open catalog validates JSON and the vault before switching catalogs; the current one is saved first. Save catalog as writes a copy with encrypted passwords and makes it active.",
                "Import backup (Ctrl+I) merges items by source or replaces the catalog after confirmation; Restore latest automatic backup uses the newest backup. Review imported paths because they may not exist on this computer.",
                "Check for updates lives in About and Tools → Check for updates. The app queries the latest GitHub release, compares versions and shows notes with a button to open the release page in your browser; if offline it warns and keeps working.",
                "Update checking never downloads or installs files automatically. The diagnostic in About → Copy diagnostics includes no passwords or personal paths.",
            ],
        },
        {
            "title": "Password vault AES-256-GCM + Argon2id",
            "intro": "Extraction passwords are no longer plain text: they are protected by authenticated encryption and an Argon2id-derived key.",
            "bullets": [
                "When you save your first password (or upgrade an older setup with plain-text passwords), Installation Center asks you to create a master password of at least 8 characters. Use a long, unique passphrase. The master password is never stored.",
                "The 256-bit key is derived with Argon2id (64 MiB, 3 iterations, 4 lanes, random salt) and each password is sealed with AES-256-GCM with a random 96-bit nonce and its own associated data. Changes to ciphertext are detected.",
                "The cofre_senhas.json file stores only salt, parameters and a verifier — never the master password or key. The key stays in memory only during the session and is discarded when Installation Center closes.",
                "Catalog files (catalogo.json and others) and backups write enc:v1:… tokens in the password field. When opening with encrypted passwords, Installation Center asks for the master password once; running or editing an item with a password requests unlock.",
                "There is no master password recovery: if you forget it, saved passwords cannot be decrypted. The master password never appears in logs, reports, simulation, diagnostic or kits. To move to another computer, bring cofre_senhas.json with the catalog/backups and remember the master password.",
                "While in use, the decrypted password exists in process memory during execution, like any typed password; the vault protects data at rest against casual reading or copying of JSON files, not against malware running under your account while the app is unlocked.",
            ],
        },
        {
            "title": "Shortcuts, accessibility, appearance and Help",
            "intro": "The Advanced interface is also designed for quick keyboard use and comfortable reading.",
            "bullets": [
                "Shortcuts: Ctrl+F search; arrow keys navigate displayed cards; Space selects/unselects the active card; Enter configures the active card; Ctrl+E configures the selected one; Ctrl+B manual backup; Ctrl+I import; Ctrl+L open logs; Ctrl+Z undo last removal; Delete remove; Alt+M opens More options; F1 opens Help.",
                "Shortcuts are ignored when focus is in text fields or dialogs. Main controls have visible focus and tooltips.",
                "In the header, selectors switch language PT/EN, theme Light/Dark and interface Basic/Advanced; preferences are saved in idioma.json, tema.json and interface.json.",
                "More options → Help has Keyboard shortcuts (F1), Installation Center tutorial (full guide), Advanced interface tutorial (this dedicated guide) and About Installation Center and licenses.",
                "While reading the tutorial, the window is fixed, cannot be resized, stays above the main window and blocks interaction with the app until you close it (Esc, X or buttons). The guided tour also locks its card: it cannot be dragged or resized, highlights and card stay on top, and the main window is only released when you finish or click Exit tutorial. The highlight boxes around the target are red and are only redrawn when the target changes, preventing blinking.",
            ],
        },
    ],
}
