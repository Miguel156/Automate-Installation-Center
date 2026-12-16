# Central de Instalação

[![Última versão](https://img.shields.io/github/v/release/Miguel156/Automate-Installation-Center?display_name=tag&style=flat-square)](https://github.com/Miguel156/Automate-Installation-Center/releases/latest)
[![Licença: MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-0B6B66?style=flat-square)](LICENSE)
[![Windows 10 e 11](https://img.shields.io/badge/Windows-10%20%7C%2011-0B6B66?style=flat-square&logo=windows&logoColor=white)](#requisitos)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-0B6B66?style=flat-square&logo=python&logoColor=white)](#desenvolvimento)
[![Testes](https://github.com/Miguel156/Automate-Installation-Center/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Miguel156/Automate-Installation-Center/actions/workflows/tests.yml)

**Instale, extraia e organize seus programas no Windows em um só lugar — agora com interface Básica e Avançada, busca e filtros, configuração em níveis, perfis editáveis, histórico, simulação, backups etiquetados, kits e relatórios.**

**Português (Brasil)** | [English](README.en.md)

| Claro | Escuro |
| :---: | :---: |
| ![Central de Instalação no tema claro, interface Avançada](docs/preview-light.png) | ![Central de Instalação no tema escuro, interface Avançada](docs/preview-dark.png) |

![Central de Instalação em inglês, tema escuro](docs/preview-en.png)

## Em resumo

| | |
| --- | --- |
| **Versão** | 1.3.0 |
| **Plataforma** | Windows 10 e 11 (x64) |
| **Interface** | Python + Tkinter |
| **Interfaces** | Básica (essencial) e Avançada (completa), com seletor no cabeçalho |
| **Temas** | Claro e Escuro, com paletas fixas |
| **Idiomas** | Português (Brasil) e Inglês |
| **Distribuição** | `CentralInstalacao.exe` (arquivo único) |
| **Licença** | MIT |

A **Central de Instalação** reúne instaladores EXE/MSI, arquivos compactados e programas portáteis em um único catálogo. Ela executa instalações silenciosas, extrai pacotes com senha, cria atalhos e mantém uma fila com progresso, log e histórico. O executável é autossuficiente: não é preciso instalar Python, Pillow ou 7-Zip na máquina de destino.

## Recursos

- **Instalação de EXE e MSI** — executa instaladores com argumentos silenciosos configuráveis; em MSI, usa modo silencioso ou passivo, com log detalhado.
- **Extração de compactados** — `.zip`, `.7z`, `.rar`, `.tar`, `.gz`, `.bz2` e `.xz`, com suporte a senha, usando o motor 7-Zip integrado.
- **Perfis de instalador** — reconhece arquivos conhecidos (7-Zip, WinRAR, VLC, Chrome e outros) e sugere os argumentos corretos. O gerenciador de perfis permite criar, editar, duplicar, importar, exportar e restaurar perfis sem editar JSON manualmente.
- **Duas interfaces** — a Básica mostra só o essencial; a Avançada revela filtros, ordenação, lista compacta, caminho do catálogo, log visível e o menu Ferramentas. A escolha fica salva.
- **Catálogo com busca, filtros e ordenação** — busca em tempo real por nome, descrição, origem, perfil, status ou tipo; filtros Todos, Prontos, Erros, Selecionados, EXE/MSI e Compactados; ordenação por padrão, nome, status ou tipo; visão em cartões ou lista compacta.
- **Configuração em níveis Básico e Avançado** — nome, origem, ação, destino e argumentos ficam à mão; senha, executável portátil, atalhos, ícone e subpasta interna aparecem em “Mostrar opções avançadas” na interface Básica e já abertas na Avançada.
- **Adicionar pasta e cadastro em lote** — varredura de uma pasta com vários instaladores e compactados, resumo em lote com perfis sugeridos, opção de aplicar os argumentos dos perfis compatíveis, revisar um por um ou configurar depois.
- **Pré-voo antes de executar** — confere origem, formato, ação, destino, permissões, espaço livre, subpasta interna e configuração dos atalhos; erros impedem a fila e avisos permitem continuar com consciência. Os cartões sinalizam origem ausente ou destino não configurado.
- **Fila e acompanhamento** — processa os itens em sequência, com progresso, parada após o item atual e registro em tempo real.
- **Histórico de execuções** — data, item, ação, resultado, duração, código de saída e link para o log; filtro por sucesso/erro, reexecução apenas das falhas, cópia de detalhes e limpeza do histórico.
- **Simulação da fila** — mostra os comandos EXE/MSI (inclusive os argumentos acrescentados automaticamente pelo app), o destino da extração e os atalhos que seriam criados, sem executar nada e sem exibir senhas.
- **Visualizador de logs** — abre o último log ou o log de um item do histórico, com busca e “Próxima ocorrência”, copiar tudo, salvar como e abrir a pasta.
- **Relatório de execução exportável** — HTML, Markdown ou JSON com resumo, itens, ações, resultado, duração, código de saída, mensagem, origem, log e hash SHA-256 dos arquivos de origem disponíveis.
- **Central de backups automáticos** — lista até 20 backups automáticos com data, motivo, quantidade de itens e prévia; restaura um backup específico, abre a pasta e cria backups manuais etiquetados. O “Restaurar último backup” rápido continua disponível.
- **Kits e grupos salvos** — salva seleções como “Kit Escritório” ou “Kit Desenvolvimento”, aplica o kit com um clique, renomeia, exclui, exporta e importa em JSON.
- **Catálogos múltiplos** — “Abrir catálogo…” e “Salvar catálogo como…” permitem separar Trabalho, Pessoal ou qualquer outro conjunto; o catálogo ativo fica salvo.
- **Verificação de atualizações** — consulta a release mais recente do GitHub, compara com a versão atual e mostra as notas com botão para abrir o download no navegador. Nunca baixa nem instala nada sozinha e avisa se estiver offline.
- **Acessibilidade e teclado** — foco visível, dicas nos controles principais, `Ctrl+F` para buscar, setas para navegar entre cartões, `Espaço` para marcar/desmarcar e `Enter` para configurar o cartão ativo, além dos atalhos anteriores.
- **Tutorial completo e tour guiado** — na primeira abertura, uma caixa de boas-vindas apresenta todas as funções e pergunta se você quer o tour guiado pela ferramenta, com 7 passos que destacam os controles. O tutorial pode ser reaberto em Mais opções → Ajuda → Tutorial da Central e funciona em Português e Inglês.
- **Menu Mais opções por contexto** — grupos Catálogo, Item selecionado (com o nome do programa), Ferramentas (na interface Avançada) e Ajuda; as ações incompatíveis ficam desabilitadas quando não há seleção ou durante a fila, e Remover aparece destacado como ação de perigo.
- **Menu de contexto nos cartões** — botão direito para configurar, abrir a pasta do item, abrir o local do arquivo de origem, copiar o caminho de origem, criar atalhos, mover para cima/baixo e remover.
- **Atalhos de teclado, Ajuda e Sobre** — `F1` mostra os atalhos; o diálogo Sobre traz versão, licença, repositório, issues, verificação de atualizações, licenças de terceiros e diagnóstico copiável sem senhas nem caminhos pessoais.
- **Desfazer remoção e feedback na barra de status** — `Ctrl+Z` ou o botão Desfazer recoloca o item na posição original; cada ação confirma o resultado na barra de status e pode oferecer atalhos como Abrir pasta ou Reexecutar falhas.
- **Dois temas fixos e interface bilíngue** — temas Claro e Escuro com a mesma identidade visual, em Português e Inglês.
- **Sem surpresas ao adicionar** — nada é executado apenas ao cadastrar um arquivo. A execução da fila sempre passa pelo pré-voo e pela confirmação.

## Novidades da versão 1.3.0

### Interface Básica e Interface Avançada

No canto superior direito há agora um seletor **Interface** com as opções **Básica** e **Avançada**. A escolha, a visão e a ordenação ficam salvas em `interface.json`.

- **Básica** — cartões simplificados (sem descrição, engrenagem ou selo de perfil), apenas **+ Adicionar**, **Configurar** e **Mais opções**, busca simples, barra de progresso e barra de status. O painel de log fica oculto; o menu Mais opções continua levando a backup, importação, restauração, adicionar pasta, pasta raiz, logs e Ajuda. A configuração do item ainda pode abrir as opções avançadas pelo botão próprio.
- **Avançada** — barras completas com **Pasta do item**, **Pasta raiz**, **Simular fila**, **Histórico** e **Backups**, filtros e ordenação, visão Cartões/Lista compacta, caminho da pasta raiz e do catálogo ativo, log visível com **Visualizar log** e menu **Ferramentas** com simulação, histórico, backups, visualizador de logs, kits, gerenciador de perfis, relatório e atualizações.

| Interface Básica | Interface Avançada |
| :---: | :---: |
| ![Interface Básica com cartões simplificados](docs/preview-basic.png) | ![Interface Avançada com filtros, ordenação e log](docs/preview-light.png) |

A versão em inglês também está disponível na interface básica: [preview-basic-en.png](docs/preview-basic-en.png).

### Catálogo inteligente: busca, filtros, ordenação e lista compacta

A busca age em tempo real sobre nome, descrição, origem, perfil, status, tipo e ação; `Ctrl+F` leva o foco ao campo e `Esc` limpa a busca. Na interface Avançada, os filtros (Todos, Prontos, Erros, Selecionados, EXE/MSI, Compactados) e a ordenação (Padrão manual, Nome A–Z, Status, Tipo) são combinados com a busca. O contador mostra quantos itens estão exibidos; **Selecionar todos** marca os resultados visíveis e o botão **Selecionar filtrados** marca todos os resultados filtrados de uma vez. A lista compacta troca os cartões por linhas com caixa de seleção, tipo, nome, status e ações.

![Lista compacta com filtros e ordenação](docs/preview-compact.png)

### Configuração em níveis e gerenciador de perfis

O editor de configuração foi unificado e totalmente traduzido. A seção principal traz nome, descrição, arquivo de origem, ação, destino, argumentos, opção silenciosa do MSI e o botão **Identificar / sugerir argumentos** com o relatório do perfil. **Mostrar opções avançadas** revela subpasta interna, executável portátil, senha (com botão Mostrar), ícone personalizado e atalhos. Na interface Avançada, essa seção já inicia aberta. O aviso de perfil sem comando confirmado, a escolha quando há mais de um perfil possível e os detalhes de compatibilidade agora seguem o idioma selecionado.

O **Gerenciador de perfis** (Ferramentas na interface Avançada) lista perfis padrão e personalizados e permite **Novo, Editar, Duplicar, Excluir, Restaurar padrão, Importar e Exportar**. Perfis personalizados ficam em `perfis_instalacao_personalizados.json`; editar um perfil padrão cria uma versão personalizada, e restaurar descarta essa personalização. Os cartões da interface Avançada exibem o selo **Perfil: nome** quando o item foi reconhecido.

| Configuração — Básico e Avançado | Gerenciador de perfis |
| :---: | :---: |
| ![Configuração com todas as opções avançadas abertas](docs/preview-config.png) | ![Gerenciador de perfis com perfis padrão](docs/preview-profiles.png) |

### Adicionar pasta e cadastro em lote

Além de escolher vários arquivos em **+ Adicionar**, o menu **Mais opções → Catálogo → Adicionar pasta com instaladores…** varre a pasta escolhida (incluindo subpastas) e reúne os formatos suportados. Para mais de um arquivo, uma janela de resumo mostra arquivo, tipo, perfil sugerido e ação padrão; você pode marcar **Aplicar argumentos dos perfis sugeridos** e usar **Adicionar todos**, **Revisar um por um** ou **Configurar depois** (para cadastrar sem aplicar perfis e ajustar os itens mais tarde). Arquivos sem perfil entram como manuais e podem ser configurados depois. Nada é executado no cadastro.

### Pré-voo, histórico e reexecução de falhas

Antes de executar a fila, o app monta um resumo detalhado e verifica:

- origem ausente, formato não suportado, ação inválida, destino obrigatório ausente ou inacessível, subpasta interna inválida e atalhos sem executável portátil (erros que impedem a execução);
- destino já existente, pouco espaço livre e EXE sem argumentos silenciosos (avisos que pedem confirmação para continuar).

Os cartões sinalizam visualmente origem ausente e destino não configurado. Cada item executado gera um registro no **Histórico de execuções** com data, duração, código de saída, mensagem e link para o log. O histórico tem filtro por todos/sucessos/erros, abertura do log, cópia de detalhes, exportação de relatório e **Reexecutar falhas**, que marca somente os itens com erro do último lote (ou dos lotes recentes) que ainda estão no catálogo. Quando uma fila termina com falhas, a barra de status também oferece **Reexecutar falhas**.

![Histórico de execuções com resultados, duração, código e log](docs/preview-history.png)

### Simulação da fila e visualizador de logs

**Simular fila** (barra da interface Avançada ou Ferramentas) mostra o que seria feito com os itens marcados: para EXE, o comando com os argumentos; para MSI, o comando `msiexec.exe` com modo silencioso/passivo, `/norestart` e caminho do log; para extrações, origem, destino e o executável interno; e os atalhos que seriam criados. Senhas aparecem apenas como “senha configurada — ocultada”. A prévia também é registrada no log, mas nada é executado.

O **Visualizador de logs** abre o último log ou o log selecionado no histórico, com busca e “Próxima ocorrência”, **Copiar tudo**, **Salvar como…** e **Abrir pasta**.

| Simulação da fila | Visualizador de logs |
| :---: | :---: |
| ![Prévia dos comandos sem executar nada](docs/preview-simulation.png) | ![Visualizador de logs com busca, cópia e salvar](docs/preview-log-viewer.png) |

### Backups automáticos, kits e relatório

A **Central de backups automáticos** lista os backups com data/hora, motivo (antes de remover, importar, alterar a raiz ou restaurar; também os manuais etiquetados), quantidade de itens, nome do arquivo e prévia dos nomes. É possível restaurar um backup específico (com backup de segurança do catálogo atual), criar um **backup manual etiquetado**, abrir a pasta e continuar usando o “Restaurar último backup” rápido. Até 20 backups automáticos entram na rotação; os manuais etiquetados ficam na mesma pasta sem serem descartados por ela.

Os **Kits** guardam o caminho de origem de uma seleção e podem ser aplicados com um clique (itens ausentes no catálogo atual são informados), renomeados, excluídos, exportados e importados em JSON.

O **Relatório de execução** exporta todo o histórico em HTML, Markdown ou JSON, com resumo, data, item, ação, resultado, duração, código, mensagem, log, origem e hash SHA-256 dos arquivos de origem que ainda existem. O hash é marcado como indisponível quando o arquivo não está presente.

| Central de backups | Kits salvos |
| :---: | :---: |
| ![Backups automáticos com motivos, quantidade e prévia](docs/preview-backups.png) | ![Kits salvos com aplicar, salvar, renomear e exportar](docs/preview-kits.png) |

### Catálogos múltiplos, atualizações e acessibilidade

Na interface Avançada, **Mais opções → Catálogo** traz **Abrir catálogo…**, **Salvar catálogo como…** e **Abrir pasta de dados**. O catálogo ativo é lembrado em `catalogo_ativo.json`; o padrão continua sendo `catalogo.json`. O nome do arquivo aparece na linha “Catálogo: …” junto à pasta raiz.

**Verificar atualizações** está disponível no diálogo Sobre e no menu Ferramentas. O app consulta a API pública de releases do GitHub, compara a versão e exibe as notas e um botão para abrir a página da release no navegador. Se estiver sem internet ou a consulta falhar, mostra um aviso e continua funcionando; nunca baixa ou instala atualizações automaticamente.

Novos atalhos: `Ctrl+F` busca; `←`, `→`, `↑` e `↓` navegam pelos cartões visíveis; `Espaço` marca/desmarca o cartão ativo; `Enter` configura o cartão ativo. Os atalhos continuam ignorados em campos de texto e diálogos. Os controles principais têm dicas (tooltips) e foco visível.

### Tutorial e tour atualizados

O tutorial completo ganhou a seção **“Novidades da versão 1.3.0: interface Básica e Avançada”**, com 9 seções em cada idioma; o tour guiado continua com 7 passos, agora destacando também os novos controles e explicando a interface Avançada e suas ferramentas. O conteúdo é carregado do módulo [`tutorial_central.py`](tutorial_central.py) e segue o idioma ativo.

| Tutorial da Central | Tour guiado |
| :---: | :---: |
| ![Tutorial completo da versão 1.3.0](docs/preview-tutorial.png) | ![Tour guiado destacando o menu Mais opções](docs/preview-tour.png) |

### Atualizações anteriores

- **1.2.0** — tutorial completo na primeira abertura, tour guiado em 7 passos e tutorial sempre disponível em Mais opções → Ajuda; imagens em inglês: [tutorial](docs/preview-tutorial-en.png) e [tour](docs/preview-tour-en.png).
- **1.1.0** — menu Mais opções organizado por contexto, menu de contexto nos cartões, atalhos de teclado, backups automáticos rotativos, restauração, desfazer remoção, Ajuda e Sobre reformulados.
- **1.0.0** — primeira versão pública com catálogo, perfis, fila, extração, atalhos e identidade visual.

## Temas e idiomas

A renovação visual usa uma identidade própria em dois modos fixos. Não há seletor de cores: você escolhe **Claro** ou **Escuro**, e a preferência é salva entre as execuções. O idioma pode ser alternado entre **PT** e **EN** no cabeçalho; a interface, os diálogos, os erros, o tutorial e o tour acompanham. O seletor **Interface** (Básica/Avançada) fica na mesma região.

| Tema | Fundo | Superfície | Texto | Acento |
| --- | --- | --- | --- | --- |
| **Claro** | `#F2F6F5` | `#FFFFFF` | `#102A2E` | `#0B6B66` |
| **Escuro** | `#0B181B` | `#13292E` | `#ECF7F4` | `#5ED3C7` |

Os pares de texto da interface são verificados para contraste **WCAG AA** (mínimo 4,5:1) em [`tests/test_interface_central.py`](tests/test_interface_central.py). Os cartões, botões em pílula, ícones arredondados, caixas de seleção, seletores e listas são desenhados diretamente em Tkinter, sem bibliotecas extras de interface. A barra de título do Windows acompanha o tema.

## Como usar

1. Baixe `CentralInstalacao.exe` na página de [Releases](https://github.com/Miguel156/Automate-Installation-Center/releases/latest) ou o pacote `CentralInstalacao-1.3.0-onefile.zip`.
2. Execute `CentralInstalacao.exe`. Não é necessário instalar Python, Pillow ou 7-Zip. Na primeira abertura, ele mostra o tutorial completo e pergunta se você quer o tour guiado pela ferramenta.
3. Escolha a interface **Básica** ou **Avançada** no cabeçalho. Você pode trocar quando quiser; na Avançada aparecem busca com filtros, ordenação, lista compacta, log e o menu Ferramentas.
4. Clique em **＋ Adicionar** e escolha instaladores (`.exe`, `.msi`) ou arquivos compactados — ou use **Mais opções → Catálogo → Adicionar pasta com instaladores…** para cadastrar uma pasta inteira.
5. Ajuste cada item: nome, descrição, ação, destino, argumentos, perfil sugerido, e as opções avançadas (senha, executável portátil, atalhos, ícone e subpasta interna).
6. Marque os programas desejados (ou aplique um kit) e clique em **Instalar selecionados**. Revise o resumo do pré-voo, incluindo eventuais avisos, e confirme.
7. Acompanhe a fila, o progresso, o log e o histórico. Use **Simular fila** antes de executar se quiser conferir os comandos; use **Parar após o item atual** para interromper com segurança.
8. Em caso de falhas, abra o **Histórico** e use **Reexecutar falhas** ou **Exportar relatório…**. Se precisar, abra **Ferramentas → Gerenciador de perfis** para ajustar sugestões de argumentos.

> Dica: `Ctrl+F` busca, as setas navegam, `Espaço` marca/desmarca e `Enter` configura o cartão ativo. Clique com o botão direito em um cartão para abrir o menu do item; use **Mais opções** para o catálogo e pressione `F1` para consultar os atalhos. A barra de status confirma cada ação e pode oferecer **Abrir pasta**, **Desfazer** ou **Reexecutar falhas**.

Seus dados ficam em `%LOCALAPPDATA%\CentralInstalacaoVisual`: `catalogo.json` (e outros catálogos escolhidos), `catalogo_ativo.json`, `interface.json`, `tema.json`, `idioma.json`, `tutorial.json`, `historico.json`, `kits.json`, `preferencias.json`, `perfis_instalacao_personalizados.json`, além de `logs`, `backups` e `icones`. O aplicativo não envia esses dados para a internet; a única consulta externa é a verificação de atualizações, quando você a solicita.

## Requisitos

- **Para usar o executável:** Windows 10 ou 11 x64. Python, Pillow e 7-Zip já estão incluídos. Alguns instaladores podem pedir permissão de administrador (UAC), acesso à internet ou reinicialização.
- **Para rodar a partir do código:** Python 3.10 ou superior com Tkinter e Pillow 10 ou superior (`pip install -r requirements.txt`). O motor 7-Zip x64 do projeto fica em `vendor/7zip`.
- **Para gerar o executável:** Python x64, pacotes de `requirements-build.txt` (Pillow e PyInstaller) e uma instalação oficial do 7-Zip x64 — detectada em `Program Files` ou indicada com `--sevenzip`.

## Desenvolvimento

```powershell
git clone https://github.com/Miguel156/Automate-Installation-Center.git
cd Automate-Installation-Center
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python central_instalacao_visual.py
```

Para executar os testes:

```powershell
python -m unittest discover -s tests -v
```

Para gerar o executável e o pacote de distribuição:

```powershell
pip install -r requirements-build.txt
python compilar.py --mode onefile
```

O executável fica em `dist\onefile\CentralInstalacao.exe` e o pacote `CentralInstalacao-1.3.0-onefile.zip` é criado na raiz do projeto. O build também gera `dist\onefile\Licencas`, o aviso `THIRD_PARTY_NOTICES.txt` e o `build_manifest.json`. Para uma versão de diagnóstico com console, use `python compilar.py --mode onedir --console`.

A versão exibida no título da janela, no selo do cabeçalho e no manifesto do build vem de `VERSION`, em [`central_instalacao_visual.py`](central_instalacao_visual.py). O pacote gerado aceita `CentralInstalacao.exe --self-test` para validar perfis, motor 7-Zip e extração com senha.

### Estrutura do projeto

| Caminho | Responsabilidade |
| --- | --- |
| [`central_instalacao_visual.py`](central_instalacao_visual.py) | Janela principal, catálogo, fila, instalação, tradução, interface dupla e diálogos das novas ferramentas |
| [`textos_130.py`](textos_130.py) | Textos PT-BR/EN da versão 1.3.0: interface, configuração, perfis, pré-voo, histórico, backups, kits, catálogos e relatórios |
| [`servicos_130.py`](servicos_130.py) | Serviços de pré-voo, simulação, backups, relatório (HTML/Markdown/JSON), hashes e consulta à release mais recente |
| [`tutorial_central.py`](tutorial_central.py) | Conteúdo do tutorial completo e do tour guiado em Português (Brasil) e Inglês |
| [`interface_central.py`](interface_central.py) | Paletas fixas, contraste, fontes e componentes desenhados em Canvas |
| [`perfis_instalacao.py`](perfis_instalacao.py) | Biblioteca e backend de reconhecimento de instaladores; o editor visual fica na janela principal |
| [`runtime_recursos.py`](runtime_recursos.py) | Motor 7-Zip embutido, subprocessos, licenças e autoteste |
| [`compilar.py`](compilar.py) | Build Windows com PyInstaller |
| [`assets/`](assets) | Ícone da marca em ICO e PNG |
| [`docs/`](docs) | Capturas reais da interface usadas nesta página |
| [`tests/`](tests) | Testes de contrato, traduções, serviços, contraste e interface |
| [`vendor/7zip/`](vendor/7zip) | Motor 7-Zip x64 e DLL |
| [`third_party_licenses/`](third_party_licenses) | Textos de licença de terceiros |

## Segurança e limitações

- As senhas dos arquivos compactados são salvas em **texto simples** no catálogo local. Não use senhas críticas. A simulação e a visualização não exibem a senha.
- Os backups (automáticos e manuais) guardam uma cópia local do catálogo, inclusive eventuais senhas em texto simples; proteja a pasta do usuário. Ao relatar um problema, use **Sobre → Copiar diagnóstico**: o texto não inclui senhas nem caminhos pessoais.
- Relatórios de execução e logs podem conter caminhos locais dos arquivos e registros das ações; compartilhe apenas com quem deve vê-los. Os relatórios calculam SHA-256 apenas dos arquivos de origem que ainda existem.
- O app executa os instaladores escolhidos por você. Ele **não é um antivírus** e não verifica a segurança dos arquivos. Use apenas arquivos de origem confiável.
- Um perfil reconhecido não garante que uma versão futura do instalador aceite os mesmos argumentos. Confira o log e o resultado de cada execução; o gerenciador de perfis permite ajustar ou criar perfis personalizados.
- A verificação de atualizações consulta a API pública do GitHub somente quando solicitada e apenas abre a página da release no navegador; ela não baixa nem instala arquivos.
- Revise os itens importados de um backup ou de outro catálogo: os caminhos salvos podem não existir neste computador. Ao alternar catálogos, o catálogo atual é salvo antes da troca.
- A interface foi pensada para escalas de tela de até 250%. Acima disso, ela limita a escala do conteúdo para manter os controles acessíveis.
- Os avisos de terceiros acompanham o projeto em [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt) e na pasta [`third_party_licenses/`](third_party_licenses).

## Contribuindo

Sugestões e correções são bem-vindas. Abra uma [Issue](https://github.com/Miguel156/Automate-Installation-Center/issues) ou envie um Pull Request descrevendo o problema e como testar a mudança. Antes de enviar, rode `python -m unittest discover -s tests -v`.

## Licença

Distribuído sob a licença [MIT](LICENSE). © 2026 Miguel156.

*Este projeto foi desenvolvido com o auxílio de inteligência artificial.*
