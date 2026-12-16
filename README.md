# Central de Instalação

[![Última versão](https://img.shields.io/github/v/release/Miguel156/Automate-Installation-Center?display_name=tag&style=flat-square)](https://github.com/Miguel156/Automate-Installation-Center/releases/latest)
[![Licença: MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-0B6B66?style=flat-square)](LICENSE)
[![Windows 10 e 11](https://img.shields.io/badge/Windows-10%20%7C%2011-0B6B66?style=flat-square&logo=windows&logoColor=white)](#requisitos)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-0B6B66?style=flat-square&logo=python&logoColor=white)](#desenvolvimento)
[![Testes](https://github.com/Miguel156/Automate-Installation-Center/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Miguel156/Automate-Installation-Center/actions/workflows/tests.yml)

**Instale, extraia e organize seus programas no Windows em um só lugar — com temas Claro e Escuro fixos, tutorial completo na primeira abertura, menu por contexto, atalhos de teclado e backups automáticos.**

**Português (Brasil)** | [English](README.en.md)

| Claro | Escuro |
| :---: | :---: |
| ![Central de Instalação no tema claro](docs/preview-light.png) | ![Central de Instalação no tema escuro](docs/preview-dark.png) |

## Em resumo

| | |
| --- | --- |
| **Versão** | 1.2.0 |
| **Plataforma** | Windows 10 e 11 (x64) |
| **Interface** | Python + Tkinter |
| **Temas** | Claro e Escuro, com paletas fixas |
| **Idiomas** | Português (Brasil) e Inglês |
| **Distribuição** | `CentralInstalacao.exe` (arquivo único) |
| **Licença** | MIT |

A **Central de Instalação** reúne instaladores EXE/MSI, arquivos compactados e programas portáteis em um único catálogo. Ela executa instalações silenciosas, extrai pacotes com senha, cria atalhos e mantém uma fila com progresso e log. O executável é autossuficiente: não é preciso instalar Python, Pillow ou 7-Zip na máquina de destino.

## Recursos

- **Instalação de EXE e MSI** — executa instaladores com argumentos silenciosos configuráveis; em MSI, usa modo silencioso ou passivo, com log detalhado.
- **Extração de compactados** — `.zip`, `.7z`, `.rar`, `.tar`, `.gz`, `.bz2` e `.xz`, com suporte a senha, usando o motor 7-Zip integrado.
- **Perfis de instalador** — reconhece arquivos conhecidos (7-Zip, WinRAR, VLC, Chrome e outros) e sugere os argumentos corretos. Você confirma antes de aplicar.
- **Fila e acompanhamento** — processa os itens em sequência, com progresso, parada após o item atual e registro em tempo real.
- **Atalhos para portáteis** — cria atalhos na área de trabalho e na lista do menu Iniciar para programas extraídos.
- **Catálogo portátil com backups automáticos** — backup manual e importação em JSON, com opção de mesclar ou substituir e ícone personalizado por item. Antes de remover, importar, alterar a pasta raiz ou restaurar, o app guarda até 20 backups automáticos rotativos.
- **Menu Mais opções por contexto** — grupos Catálogo, Item selecionado (com o nome do programa) e Ajuda; as ações incompatíveis ficam desabilitadas quando não há seleção ou durante a fila, e Remover aparece destacado como ação de perigo.
- **Menu de contexto nos cartões** — botão direito para configurar, abrir a pasta do item, abrir o local do arquivo de origem, copiar o caminho de origem, criar atalhos, mover para cima/baixo e remover.
- **Atalhos de teclado, Ajuda e Sobre** — `F1` mostra os atalhos; o diálogo Sobre traz versão, licença, repositório, issues, licenças de terceiros e diagnóstico copiável sem senhas nem caminhos pessoais.
- **Desfazer remoção e feedback na barra de status** — `Ctrl+Z` ou o botão Desfazer recoloca o item na posição original; cada ação confirma o resultado na barra de status e pode oferecer atalhos como Abrir pasta.
- **Tutorial completo e tour guiado** — na primeira abertura, uma caixa de boas-vindas apresenta todas as funções do app e pergunta se você quer fazer um tutorial guiado pela ferramenta, com 7 passos que destacam os controles. O tutorial pode ser reaberto em Mais opções → Ajuda → Tutorial da Central e funciona em Português e Inglês.
- **Dois temas fixos e interface bilíngue** — temas Claro e Escuro com a mesma identidade visual, em Português e Inglês.
- **Sem surpresas ao adicionar** — nada é executado apenas ao cadastrar um arquivo. A execução da fila sempre pede confirmação.

## Novidades da versão 1.2.0

### Tutorial completo na primeira abertura

Na primeira vez que a Central é aberta, uma caixa de boas-vindas apresenta um guia completo sobre o que o aplicativo faz e tudo o que você pode fazer com ele: catálogo, adição e configuração de programas, tipos de ação, fila de instalação, perfis de instalador, atalhos, menus, backups, restauração, desfazer, pasta raiz, logs, temas, idiomas e segurança.

No rodapé da caixa, o app pergunta: **“Quer fazer um tutorial guiado pela ferramenta agora?”**, com as opções **Agora não** e **Fazer tutorial pela ferramenta**. A escolha fica salva em `%LOCALAPPDATA%\CentralInstalacaoVisual\tutorial.json`, então essa caixa de primeiro uso não aparece de novo nas próximas aberturas.

![Caixa de tutorial completo na primeira abertura](docs/preview-tutorial.png)

### Tour guiado pela ferramenta

Ao escolher **Fazer tutorial pela ferramenta**, um cartão de tutorial guiado conduz você por 7 passos — catálogo, adicionar arquivos, selecionar e configurar, instalar ou extrair, Mais opções, backups/desfazer/status e temas/idioma/ajuda. Cada passo destaca o controle correspondente na janela e pode ser navegado com **Anterior**, **Próximo**, **Concluir** ou **Sair do tutorial**, além das setas `←`/`→` e de `Esc`.

![Tour guiado destacando o menu Mais opções](docs/preview-tour.png)

### Tutorial sempre disponível em Mais opções

O tutorial completo também pode ser aberto a qualquer momento em **Mais opções → Ajuda → Tutorial da Central…** ou pelo botão **Abrir tutorial completo** na janela de Ajuda (`F1`). Todo o conteúdo, os botões, o tour guiado e os textos de status existem em **Português (Brasil)** e **Inglês**, seguem o tema Claro/Escuro ativo e usam a mesma identidade visual dos demais diálogos. Durante a fila, o tutorial pode ser lido normalmente, mas o botão do tour guiado fica desabilitado.

## Novidades da versão 1.1.0

### Mais opções organizado por contexto

O botão **Mais opções** agora abre três grupos:

- **Catálogo** — fazer backup, importar backup, restaurar o último backup automático, alterar a pasta raiz e abrir as pastas de dados do app e de logs.
- **Item selecionado — nome do programa** — configurar programa, abrir a pasta do item, criar atalhos e remover. Sem seleção, o grupo fica desabilitado com a dica “Selecione um programa no catálogo”. Durante a fila, ficam disponíveis apenas as ações seguras, como abrir pastas e a Ajuda.
- **Ajuda** — atalhos de teclado e Sobre a Central e licenças.

### Menu de contexto do cartão

Clique com o **botão direito** em um cartão para abrir: Configurar programa…, Abrir pasta do item, Abrir local do arquivo de origem, Copiar caminho de origem, Criar atalhos do item…, Mover para cima, Mover para baixo e Remover do catálogo…. As setas de movimentação ficam desabilitadas nos limites da lista, Criar atalhos fica desabilitado quando o item não tem atalhos configurados e Remover aparece em vermelho. Um duplo clique no cartão continua abrindo a configuração.

### Atalhos de teclado

| Atalho | Ação |
| --- | --- |
| `Ctrl+B` | Fazer backup do catálogo |
| `Ctrl+I` | Importar backup do catálogo |
| `Ctrl+L` | Abrir pasta de logs |
| `Ctrl+E` | Configurar item selecionado |
| `Delete` | Remover item selecionado (com confirmação) |
| `Ctrl+Z` | Desfazer a última remoção |
| `Alt+M` | Abrir o menu Mais opções |
| `F1` | Abrir a janela de atalhos |

Os atalhos são ignorados quando o foco está em um campo de texto ou em um diálogo.

### Backups automáticos, restauração e desfazer

Antes de remover, importar, alterar a pasta raiz ou restaurar um backup, o app salva automaticamente o catálogo em `%LOCALAPPDATA%\CentralInstalacaoVisual\backups`. A pasta mantém no máximo **20 backups automáticos**; os mais antigos são descartados. Em **Mais opções → Catálogo → Restaurar último backup automático…** é possível voltar ao backup mais recente. O catálogo atual é copiado antes de ser substituído, e a data do backup aparece na confirmação.

Depois de remover um item, use **Desfazer** na barra de status ou `Ctrl+Z` para recolocá-lo na posição original. O desfazer vale para a última remoção e é descartado quando outra ação estrutural acontece (mover, importar, alterar a raiz ou restaurar). Remover do catálogo não apaga o instalador de origem nem a pasta extraída.

## Temas

A renovação visual usa uma identidade própria em dois modos fixos. Não existe mais seletor de cores: você escolhe apenas entre **Claro** e **Escuro**, e a preferência é salva entre as execuções. Na primeira abertura, o app acompanha o modo claro ou escuro do Windows.

| Tema | Fundo | Superfície | Texto | Acento |
| --- | --- | --- | --- | --- |
| **Claro** | `#F2F6F5` | `#FFFFFF` | `#102A2E` | `#0B6B66` |
| **Escuro** | `#0B181B` | `#13292E` | `#ECF7F4` | `#5ED3C7` |

Os pares de texto da interface são verificados para contraste **WCAG AA** (mínimo 4,5:1) em [`tests/test_interface_central.py`](tests/test_interface_central.py). Os cartões, botões em pílula, ícones arredondados, caixas de seleção e seletores de tema/idioma são desenhados diretamente em Tkinter, sem bibliotecas extras de interface. A barra de título do Windows também acompanha o tema.

## Como usar

1. Baixe `CentralInstalacao.exe` na página de [Releases](https://github.com/Miguel156/Automate-Installation-Center/releases/latest) ou o pacote `CentralInstalacao-1.2.0-onefile.zip`.
2. Execute `CentralInstalacao.exe`. Não é necessário instalar Python, Pillow ou 7-Zip. Na primeira abertura, ele mostra o tutorial completo e pergunta se você quer o tour guiado pela ferramenta.
3. Clique em **＋ Adicionar** e escolha instaladores (`.exe`, `.msi`) ou arquivos compactados.
4. Ajuste cada item conforme necessário: argumentos, pasta de extração, senha, atalhos e ícone.
5. Marque os programas desejados e clique em **Instalar selecionados**. Confirme a execução.
6. Acompanhe a fila, o log e o resultado de cada item. Para interromper com segurança, use **Parar após o item atual**.

> Dica: clique com o botão direito em um cartão para abrir o menu do item, use **Mais opções** para as ações do catálogo e pressione `F1` para consultar os atalhos. A barra de status confirma o resultado de cada ação e pode oferecer **Abrir pasta** ou **Desfazer**.

Seus dados ficam em `%LOCALAPPDATA%\CentralInstalacaoVisual` — catálogo, preferências, tema, idioma, ícones, logs, backups automáticos e a preferência do tutorial. O aplicativo não envia esses dados para a internet.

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

O executável fica em `dist\onefile\CentralInstalacao.exe` e o pacote `CentralInstalacao-1.2.0-onefile.zip` é criado na raiz do projeto. O build também gera `dist\onefile\Licencas`, o aviso `THIRD_PARTY_NOTICES.txt` e o `build_manifest.json`. Para uma versão de diagnóstico com console, use `python compilar.py --mode onedir --console`.

A versão exibida no título da janela, no selo do cabeçalho e no manifesto do build vem de `VERSION`, em [`central_instalacao_visual.py`](central_instalacao_visual.py). O pacote gerado aceita `CentralInstalacao.exe --self-test` para validar perfis, motor 7-Zip e extração com senha.

### Estrutura do projeto

| Caminho | Responsabilidade |
| --- | --- |
| [`central_instalacao_visual.py`](central_instalacao_visual.py) | Janela principal, catálogo, fila, instalação, tradução e diálogos |
| [`tutorial_central.py`](tutorial_central.py) | Conteúdo do tutorial completo e do tour guiado em Português (Brasil) e Inglês |
| [`interface_central.py`](interface_central.py) | Paletas fixas, contraste, fontes e componentes desenhados em Canvas |
| [`perfis_instalacao.py`](perfis_instalacao.py) | Reconhecimento de instaladores e editor de configuração de perfis |
| [`runtime_recursos.py`](runtime_recursos.py) | Motor 7-Zip embutido, subprocessos, licenças e autoteste |
| [`compilar.py`](compilar.py) | Build Windows com PyInstaller |
| [`assets/`](assets) | Ícone da marca em ICO e PNG |
| [`docs/`](docs) | Capturas reais da interface usadas nesta página |
| [`tests/`](tests) | Testes de contrato, contraste e traduções |
| [`vendor/7zip/`](vendor/7zip) | Motor 7-Zip x64 e DLL |
| [`third_party_licenses/`](third_party_licenses) | Textos de licença de terceiros |

## Segurança e limitações

- As senhas dos arquivos compactados são salvas em **texto simples** no catálogo local. Não use senhas críticas.
- Os backups automáticos guardam uma cópia local do catálogo, inclusive eventuais senhas em texto simples; proteja a pasta do usuário. Ao relatar um problema, use **Sobre → Copiar diagnóstico**: o texto não inclui senhas nem caminhos pessoais.
- O app executa os instaladores escolhidos por você. Ele **não é um antivírus** e não verifica a segurança dos arquivos. Use apenas arquivos de origem confiável.
- Um perfil reconhecido não garante que uma versão futura do instalador aceite os mesmos argumentos. Confira o log e o resultado de cada execução.
- Revise os itens importados de um backup: os caminhos salvos podem não existir neste computador.
- A interface foi pensada para escalas de tela de até 250%. Acima disso, ela limita a escala do conteúdo para manter os controles acessíveis.
- Os avisos de terceiros acompanham o projeto em [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt) e na pasta [`third_party_licenses/`](third_party_licenses).

## Contribuindo

Sugestões e correções são bem-vindas. Abra uma [Issue](https://github.com/Miguel156/Automate-Installation-Center/issues) ou envie um Pull Request descrevendo o problema e como testar a mudança. Antes de enviar, rode `python -m unittest discover -s tests -v`.

## Licença

Distribuído sob a licença [MIT](LICENSE). © 2026 Miguel156.

*Este projeto foi desenvolvido com o auxílio de inteligência artificial.*
