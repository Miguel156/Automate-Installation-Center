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
