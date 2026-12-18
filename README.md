# Central de Instalação

[![Última versão](https://img.shields.io/github/v/release/Miguel156/Automate-Installation-Center?display_name=tag&style=flat-square)](https://github.com/Miguel156/Automate-Installation-Center/releases/latest)
[![Licença: MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-0B6B66?style=flat-square)](LICENSE)
[![Windows 10 e 11](https://img.shields.io/badge/Windows-10%20%7C%2011-0B6B66?style=flat-square&logo=windows&logoColor=white)](#requisitos)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-0B6B66?style=flat-square&logo=python&logoColor=white)](#desenvolvimento)
[![Testes](https://github.com/Miguel156/Automate-Installation-Center/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Miguel156/Automate-Installation-Center/actions/workflows/tests.yml)

**Instale, extraia e organize seus programas no Windows em um só lugar — agora com interface Básica e Avançada, tutorial dedicado da interface Avançada, tour guiado fixo e travado com caixas de destaque vermelhas e sem piscar, ícones automáticos dos aplicativos, cofre de senhas AES-256-GCM + Argon2id, busca e filtros, perfis editáveis, histórico, simulação, backups etiquetados, kits e relatórios.**

**Português (Brasil)** | [English](README.en.md)

| Claro | Escuro |
| :---: | :---: |
| ![Central de Instalação no tema claro, interface Avançada com ícones automáticos](docs/preview-light.png) | ![Central de Instalação no tema escuro, interface Avançada](docs/preview-dark.png) |

![Central de Instalação em inglês, tema claro](docs/preview-en.png)

O tutorial dedicado explica a interface Avançada em detalhes, e a janela fica fixa e travada sobre o aplicativo durante a leitura:

![Tutorial da interface Avançada em português](docs/preview-tutorial-advanced.png)

## Em resumo

| | |
| --- | --- |
| **Versão** | 1.3.3 |
| **Plataforma** | Windows 10 e 11 (x64) |
| **Interface** | Python + Tkinter |
| **Interfaces** | Básica (essencial) e Avançada (completa), com seletor no cabeçalho |
| **Temas** | Claro e Escuro, com paletas fixas |
| **Idiomas** | Português (Brasil) e Inglês |
| **Cofre de senhas** | AES-256-GCM + Argon2id (senha mestra definida por você) |
| **Distribuição** | `CentralInstalacao.exe` (arquivo único) |
| **Licença** | MIT |

A **Central de Instalação** reúne instaladores EXE/MSI, arquivos compactados e programas portáteis em um único catálogo. Ela executa instalações silenciosas, extrai pacotes com senha, cria atalhos e mantém uma fila com progresso, log e histórico. O executável é autossuficiente: não é preciso instalar Python, Pillow ou 7-Zip na máquina de destino.

## Recursos

- **Instalação de EXE e MSI** — executa instaladores com argumentos silenciosos configuráveis; em MSI, usa modo silencioso ou passivo, com log detalhado.
- **Extração de compactados** — `.zip`, `.7z`, `.rar`, `.tar`, `.gz`, `.bz2` e `.xz`, com suporte a senha, usando o motor 7-Zip integrado.
- **Perfis de instalador** — reconhece arquivos conhecidos (7-Zip, WinRAR, VLC, Chrome e outros) e sugere os argumentos corretos. O gerenciador de perfis permite criar, editar, duplicar, importar, exportar e restaurar perfis sem editar JSON manualmente.
- **Duas interfaces** — a Básica mostra só o essencial; a Avançada revela filtros, ordenação, lista compacta, caminho do catálogo, log visível e o menu Ferramentas. A escolha fica salva.
- **Tutorial dedicado da interface Avançada** — guia detalhado em 15 seções, em Português e Inglês, cobrindo a barra de ações e o menu Ferramentas, busca/filtros/ordenação, cartões e lista compacta, configuração Básica × Avançada, perfis, cadastro em lote, pré-voo, histórico, simulação, logs, backups, kits, catálogos múltiplos, atualizações, atalhos e o cofre de senhas. Acesse por **Mais opções → Ajuda → Tutorial da interface Avançada** ou pelo botão na Ajuda (`F1`). A janela não pode ser redimensionada nem movida e fica no topo, bloqueando a janela principal até ser fechada.
- **Ícones automáticos dos aplicativos** — os cartões da interface Avançada extraem o ícone real do instalador `.exe`/`.msi`, do executável portátil já extraído ou do executável interno, usando a API do Windows e cache em `icones/auto-*.png`. Um ícone personalizado escolhido por você tem prioridade; quando não há ícone extraível, o selo EXE/MSI/ZIP continua como fallback. Nada é executado para ler o ícone.
- **Cofre de senhas criptografado** — as senhas dos compactados são protegidas por **AES-256-GCM** com chave derivada por **Argon2id** (64 MiB, 3 iterações, 4 fluxos), a partir de uma senha mestra de pelo menos 8 caracteres que você define. A senha mestra não é armazenada e não tem recuperação; a chave fica somente na memória durante a sessão. Catálogo, backups e cópias antigas em texto simples são migrados para tokens `enc:v1:…`.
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
- **Tutorial completo, tutorial Avançado e tour guiado** — na primeira abertura, uma caixa de boas-vindas apresenta todas as funções e pergunta se você quer o tour guiado pela ferramenta, com 7 passos que destacam os controles. O tutorial completo (12 seções, incluindo as novidades 1.3.3), o tutorial dedicado da interface Avançada (15 seções) e o tour funcionam em Português e Inglês. O tour guiado — aberto pelo tutorial geral ou pelo Avançado — mantém o cartão fixo, travado e no topo, sem poder ser movido nem redimensionado, até você concluir ou clicar em Sair do tutorial; as caixas de destaque ao redor do alvo são vermelhas e ficam estáveis, sem piscar.
- **Menu Mais opções por contexto** — grupos Catálogo, Item selecionado (com o nome do programa), Ferramentas (na interface Avançada) e Ajuda; as ações incompatíveis ficam desabilitadas quando não há seleção ou durante a fila, e Remover aparece destacado como ação de perigo.
- **Menu de contexto nos cartões** — botão direito para configurar, abrir a pasta do item, abrir o local do arquivo de origem, copiar o caminho de origem, criar atalhos, mover para cima/baixo e remover.
- **Atalhos de teclado, Ajuda e Sobre** — `F1` mostra os atalhos; o diálogo Sobre traz versão, licença, repositório, issues, verificação de atualizações, licenças de terceiros e diagnóstico copiável sem senhas nem caminhos pessoais.
- **Desfazer remoção e feedback na barra de status** — `Ctrl+Z` ou o botão Desfazer recoloca o item na posição original; cada ação confirma o resultado na barra de status e pode oferecer atalhos como Abrir pasta ou Reexecutar falhas.
- **Dois temas fixos e interface bilíngue** — temas Claro e Escuro com a mesma identidade visual, em Português e Inglês.
- **Sem surpresas ao adicionar** — nada é executado apenas ao cadastrar um arquivo. A execução da fila sempre passa pelo pré-voo e pela confirmação.

## Novidades da versão 1.3.3

### Caixas de destaque do tour em vermelho e sem piscar

Durante o tour guiado, as quatro bordas que contornam o controle explicado agora são **vermelhas** — `#D32F2F` no tema claro e `#FF5252` no escuro —, com 4 px de espessura, para destacar mais o alvo para o usuário.

A piscação foi corrigida na raiz: a posição e o levantamento (`lift`) das molduras só são aplicados quando o alvo ou suas coordenadas mudam. Antes, a cada 120 ms o app reaplicava geometria, `deiconify` e `lift` nas quatro janelas de destaque, o que fazia as bordas piscarem sem parar. Agora, durante o mesmo passo, nenhum redraw ou `lift` é repetido; as bordas ficam paradas e estáveis enquanto o tour aguarda a ação do usuário. O cache de posição é renovado quando o passo muda, quando o alvo se move e é limpo ao sair do tour ou reconstruir a interface.

- Vale para todos os passos e para os dois temas, nos tours iniciados pelo **Tutorial da Central** e pelo **Tutorial da interface Avançada**. A trava do cartão e o bloqueio da janela principal da 1.3.2 continuam funcionando.
- O tutorial completo agora tem **12 seções por idioma** (nova seção “Novidades da versão 1.3.3: caixas de destaque vermelhas e sem piscar”); o tutorial dedicado da interface Avançada continua com **15 seções** e menciona as caixas vermelhas e estáveis.
- A política de segurança em [`SECURITY.md`](SECURITY.md) (versão 1.2) passa a indicar a **1.3.3** como versão suportada; a 1.3.2 e anteriores deixam de receber correções.
- Validação: com o passo estabilizado, contadores instrumentados de `deiconify`, `lift` e `geometry` nas quatro molduras registraram **zero chamadas** durante 1,5 s em repouso (antes eram reaplicadas a cada 120 ms); as cores vermelhas foram conferidas nos temas claro e escuro, e a trava do cartão continua revertendo tentativas de movimento.

| Tour guiado — caixas vermelhas (PT) | Tour guiado — caixas vermelhas (EN) |
| :---: | :---: |
| ![Tour guiado com caixas de destaque vermelhas](docs/preview-tour.png) | ![Guided tour with red highlight boxes](docs/preview-tour-en.png) |

## Novidades da versão 1.3.2

### Tour guiado fixo e travado nos dois fluxos

A versão 1.3.1 deixou as janelas dos tutoriais (geral e Avançado) fixas e travadas, mas o cartão do **tutorial guiado** ainda podia ser arrastado pelo título. A 1.3.2 corrige isso para os dois caminhos que iniciam o tour — o **Tutorial da Central** (geral) e o **Tutorial da interface Avançada** — usando o mesmo tour de 7 passos.

- O cartão do **Tutorial guiado** não pode ser arrastado nem redimensionado. A posição-alvo do passo atual é guardada e reaplicada continuamente (a cada 120 ms), com `SetWindowPos` no Windows para resistir ao arrasto e reação imediata (15 ms) a qualquer evento de movimento/redimensionamento. A janela permanece no topo (`-topmost`), com foco e `grab_set`.
- A janela principal fica desabilitada (`-disabled`) e não aceita cliques durante o tour, como já ocorria; agora o próprio cartão também fica imóvel.
- O cartão só é liberado ao **concluir o último passo (Concluir)** ou ao **sair do tutorial** pelo botão **Sair do tutorial**, por `Esc` ou pelo botão de fechar (`X`). Ao sair, os destaques são removidos, a janela principal é reabilitada e o status confirma o término.
- O app continua reposicionando o cartão automaticamente perto do controle destacado a cada passo — inclusive na interface Avançada, para não cobrir o alvo —, mas o usuário não consegue movimentá-lo; se tentar arrastar, o cartão volta à posição do passo atual em milissegundos.
- Na 1.3.2, o tutorial completo passou a ter **11 seções por idioma** (seção “Novidades da versão 1.3.2: tour guiado fixo e travado”); a 1.3.3 acrescentou a 12ª seção, e o tutorial dedicado da interface Avançada continua com **15 seções**, com o texto atualizado sobre a trava do tour.
- Na 1.3.2, a política de segurança em [`SECURITY.md`](SECURITY.md) (versão 1.1) passou a indicar a **1.3.2** como versão suportada; a 1.3.3 atualizou a política para a versão 1.2 e a **1.3.3**.

| Tour guiado (PT) | Tour guiado (EN) |
| :---: | :---: |
| ![Tour guiado com cartão fixo e travado](docs/preview-tour.png) | ![Guided tour with fixed and locked card](docs/preview-tour-en.png) |

A validação cobre os dois fluxos: tentativa de mover e redimensionar o cartão por Tk e por `SetWindowPos`, bloqueio da janela principal, conclusão com **Concluir** e saída com **Sair do tutorial**.

## Novidades da versão 1.3.1

### Tutorial dedicado da interface Avançada, com janela fixa e travada

A interface Avançada ganhou um tutorial próprio, detalhado e independente do tutorial completo. Ele tem **15 seções em cada idioma** e explica, com exemplos de uso:

- a barra de ações e o menu **Ferramentas**, incluindo quando cada comando fica habilitado;
- busca em tempo real, filtros combinados (Todos, Prontos, Erros, Selecionados, EXE/MSI, Compactados), ordenação e o contador de resultados;
- cartões completos, **Lista compacta**, selo de perfil e os ícones automáticos/personalizados;
- **opções Básicas e opções Avançadas** da configuração: o que aparece nas duas interfaces, o que fica atrás de “Mostrar opções avançadas” e como agem subpasta interna, executável portátil e atalhos;
- perfis de instalador e o **Gerenciador de perfis**, cadastro em lote por pasta, pré-voo, fila, parada segura, histórico, **Reexecutar falhas** e relatórios HTML/Markdown/JSON;
- simulação e **Visualizador de logs**, backups automáticos/manuais, kits, catálogos múltiplos e verificação de atualizações;
- o **cofre de senhas** e seu impacto no catálogo, nos backups e no uso diário;
- atalhos de teclado, acessibilidade, aparência, diagnóstico e boas práticas de segurança.

O tutorial é aberto por **Mais opções → Ajuda → Tutorial da interface Avançada…** ou pelo botão **Tutorial da interface Avançada** no diálogo de Ajuda (`F1`). Ele funciona em Português e Inglês, seguindo o idioma ativo.

Enquanto a janela do tutorial está aberta, ela é **fixa e travada**: não pode ser redimensionada, fica sempre no topo (`-topmost`), mantém o foco e a geometria reaplicados a cada 220 ms (com `SetWindowPos` no Windows para resistir a arrastos), captura a entrada (`grab_set`) e deixa a janela principal **desabilitada** (`-disabled`). Assim o usuário não consegue sobrepor, mover ou interagir com a Central enquanto lê. O bloqueio é removido ao fechar por `Esc`, pelo “X” ou pelo botão **Fechar** — e, se o tutorial for fechado com **Iniciar tour guiado**, o tour assume o bloqueio e os destaques no topo. O tutorial automático de primeira abertura continua funcionando como antes: na primeira vez ele aparece; depois, só quando solicitado. O tour guiado também passou a bloquear a janela principal enquanto está ativo.

| Tutorial da interface Avançada (PT) | Tutorial da interface Avançada (EN) |
| :---: | :---: |
| ![Tutorial dedicado da interface Avançada em português](docs/preview-tutorial-advanced.png) | ![Tutorial dedicado da interface Avançada em inglês](docs/preview-tutorial-advanced-en.png) |

Na 1.3.1, o tutorial completo recebeu a seção **“Novidades da versão 1.3.1: tutorial Avançado, ícones e cofre”** e passou a ter 10 seções por idioma; a 1.3.2 acrescentou a seção de novidades 1.3.2 (11 seções) e a 1.3.3 a seção de caixas de destaque vermelhas (12 seções). As imagens em inglês estão em [preview-tutorial-en.png](docs/preview-tutorial-en.png) e [preview-tour-en.png](docs/preview-tour-en.png).

### Ícones automáticos dos aplicativos

Os cartões da interface Avançada agora mostram o **ícone real do aplicativo** quando ele pode ser obtido. A extração é feita localmente com a API do Windows (`SHGetFileInfoW` e, como alternativa, `ExtractIconExW`), convertendo o `HICON` para PNG RGBA de até 64×64 com biblioteca Pillow; se o bitmap de cor tiver alfa vazio, a máscara do ícone é usada como transparência. O arquivo original nunca é alterado e **nada é executado** para ler o ícone.

A ordem de prioridade é:

1. **ícone personalizado** escolhido no editor (PNG/JPG em `icon`), que sempre vence;
2. executável portátil extraído (`dest/portable`), quando a ação é de extração e o `.exe` já existe em disco;
3. instalador interno (`dest/inner`) para itens “Extrair e instalar”, quando é um `.exe`/`.msi` já disponível;
4. o próprio arquivo de origem, se for `.exe` ou `.msi` existente;
5. se o item é um compactado ainda não extraído ou o arquivo não tem ícone extraível, o cartão mantém o **selo EXE/MSI/ZIP** como fallback.

Os PNGs extraídos ficam em `%LOCALAPPDATA%\CentralInstalacaoVisual\icones\auto-<hash>.png`, com nome derivado de caminho resolvido, tamanho e data de modificação do arquivo — o cache é reutilizado e renovado automaticamente quando o instalador muda. O ícone personalizado pode ser removido com **Limpar** no editor para que o ícone automático volte a aparecer. O ícone também é verificado no autoteste do executável (`icon_extraction`).

### Cofre de senhas: AES-256-GCM + Argon2id

As senhas dos arquivos compactados deixaram de ser gravadas em texto simples. A proteção escolhida foi **AES-256-GCM + Argon2id**, com senha mestra definida por você:

- Na primeira senha salva (ou ao atualizar um catálogo/backup antigo com senhas em texto simples), a Central pede para **criar uma senha mestra** com pelo menos 8 caracteres e confirmação. Use uma frase longa e única. A senha mestra não é armazenada em lugar algum e não há recuperação.
- A chave de 256 bits é derivada com **Argon2id** — 64 MiB de memória, 3 iterações, 4 fluxos, sal aleatório de 16 bytes e saída de 32 bytes (`time_cost=3`, `memory_cost=65536`, `parallelism=4`). Cada senha é cifrada com **AES-256-GCM**, nonce aleatório de 96 bits e dado associado próprio; o resultado é gravado como token `enc:v1:…` no campo `password`.
- O arquivo `cofre_senhas.json` guarda apenas versão, algoritmo, parâmetros, sal e um verificador da senha mestra (também selado com AES-GCM). Ele **não** contém a senha mestra nem a chave. A chave derivada existe somente na memória durante a sessão e é descartada ao fechar a Central.
- Ao abrir a Central com senhas cifradas, o desbloqueio é pedido uma vez; ao executar ou editar um item com senha, o cofre pede desbloqueio se ainda estiver bloqueado. Enquanto bloqueado, salvar preserva os tokens existentes e **não grava senhas em texto simples**; operações que precisam de senha são canceladas ou pedem a senha mestra.
- Ao criar o cofre, o catálogo ativo e arquivos JSON/`.bak` locais antigos (catálogo, backups automáticos, backups manuais etiquetados e cópias `.bak`) que ainda tinham senhas em texto simples são migrados automaticamente para tokens cifrados. Backups novos, manuais e automáticos, já nascem cifrados; o catálogo padrão e os catálogos abertos com **Salvar catálogo como** também.
- Logs, simulação, relatórios, kits e **Sobre → Copiar diagnóstico** nunca exibem senhas. A senha descriptografada existe na memória do processo durante a execução do item, como qualquer senha digitada; o cofre protege os arquivos em repouso, não um computador comprometido por malware enquanto a sessão está desbloqueada.
- **Guarde a senha mestra com cuidado.** Se esquecê-la, as senhas salvas não poderão ser lidas — não existe pergunta secreta, chave de recuperação, backdoor ou suporte do desenvolvedor. Para levar os dados a outro computador, copie também `cofre_senhas.json` e leve a senha mestra; o arquivo sozinho não descriptografa nada.

O cofre é compatível com a biblioteca `cryptography` (AES-GCM) e `argon2-cffi` (Argon2id), empacotadas no executável. O autoteste do build (`--self-test`) cria um cofre temporário, desbloqueia, cifra e decifra uma senha e confirma que ela não aparece em texto simples no arquivo nem no token.

| Criação do cofre (PT) | Criação do cofre (EN) |
| :---: | :---: |
| ![Diálogo de criação do cofre de senhas em português](docs/preview-vault.png) | ![Diálogo de criação do cofre de senhas em inglês](docs/preview-vault-en.png) |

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

Na versão 1.3.0, o tutorial completo ganhou a seção **“Novidades da versão 1.3.0: interface Básica e Avançada”** e passou a ter 9 seções em cada idioma; na 1.3.1 passou a 10 seções, na 1.3.2 a 11 seções e na 1.3.3 a 12 seções. O tour guiado continua com 7 passos, destacando os novos controles e explicando a interface Avançada e suas ferramentas; desde a 1.3.2 o cartão do tour fica fixo e travado até concluir ou sair do tutorial, e desde a 1.3.3 as caixas de destaque são vermelhas e estáveis, sem piscar. O conteúdo é carregado do módulo [`tutorial_central.py`](tutorial_central.py) e segue o idioma ativo.

| Tutorial da Central | Tour guiado |
| :---: | :---: |
| ![Tutorial completo da versão 1.3.3](docs/preview-tutorial.png) | ![Tour guiado destacando o menu Mais opções com caixas vermelhas](docs/preview-tour.png) |

### Atualizações anteriores

- **1.3.2** — tour guiado com cartão fixo e travado nos fluxos geral e Avançado, liberado apenas ao concluir ou sair do tutorial; política de segurança atualizada para 1.3.2.
- **1.3.1** — tutorial dedicado da interface Avançada, janela de tutorial fixa/travada, ícones automáticos dos aplicativos e cofre de senhas AES-256-GCM + Argon2id; política de segurança em `SECURITY.md`.
- **1.3.0** — interface Básica/Avançada, busca, filtros, ordenação, lista compacta, configuração em níveis, gerenciador de perfis, cadastro em lote, pré-voo, histórico, reexecução de falhas, simulação, visualizador de logs, backups, kits, catálogos múltiplos, relatórios e verificação de atualizações.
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

1. Baixe `CentralInstalacao.exe` na página de [Releases](https://github.com/Miguel156/Automate-Installation-Center/releases/latest) ou o pacote `CentralInstalacao-1.3.3-onefile.zip`.
2. Execute `CentralInstalacao.exe`. Não é necessário instalar Python, Pillow, 7-Zip, `cryptography` ou `argon2-cffi`. Na primeira abertura, ele mostra o tutorial completo e pergunta se você quer o tour guiado pela ferramenta; o **Tutorial da interface Avançada** fica em **Mais opções → Ajuda**. Durante o tour — iniciado pelo tutorial geral ou pelo Avançado — o cartão fica fixo e travado até você concluir ou clicar em **Sair do tutorial**, e as caixas de destaque ao redor do alvo ficam vermelhas e estáveis.
3. Escolha a interface **Básica** ou **Avançada** no cabeçalho. Você pode trocar quando quiser; na Avançada aparecem busca com filtros, ordenação, lista compacta, log e o menu Ferramentas.
4. Clique em **＋ Adicionar** e escolha instaladores (`.exe`, `.msi`) ou arquivos compactados — ou use **Mais opções → Catálogo → Adicionar pasta com instaladores…** para cadastrar uma pasta inteira. Na interface Avançada, os cartões mostram o ícone real do aplicativo quando disponível.
5. Ajuste cada item: nome, descrição, ação, destino, argumentos, perfil sugerido, e as opções avançadas (senha, executável portátil, atalhos, ícone personalizado e subpasta interna). Ao salvar a primeira senha de compactado, crie a **senha mestra** do cofre (mínimo 8 caracteres, sem recuperação); nas próximas sessões o cofre pede desbloqueio.
6. Marque os programas desejados (ou aplique um kit) e clique em **Instalar selecionados**. Revise o resumo do pré-voo, incluindo eventuais avisos, e confirme.
7. Acompanhe a fila, o progresso, o log e o histórico. Use **Simular fila** antes de executar se quiser conferir os comandos; use **Parar após o item atual** para interromper com segurança.
8. Em caso de falhas, abra o **Histórico** e use **Reexecutar falhas** ou **Exportar relatório…**. Se precisar, abra **Ferramentas → Gerenciador de perfis** para ajustar sugestões de argumentos.
9. Para dominar todos os recursos, abra **Mais opções → Ajuda → Tutorial da interface Avançada…** (ou use o botão no diálogo `F1`). A janela do tutorial fica fixa e travada sobre o aplicativo até ser fechada.

> Dica: `Ctrl+F` busca, as setas navegam, `Espaço` marca/desmarca e `Enter` configura o cartão ativo. Clique com o botão direito em um cartão para abrir o menu do item; use **Mais opções** para o catálogo e pressione `F1` para consultar os atalhos. A barra de status confirma cada ação e pode oferecer **Abrir pasta**, **Desfazer** ou **Reexecutar falhas**.

Seus dados ficam em `%LOCALAPPDATA%\CentralInstalacaoVisual`: `catalogo.json` (e outros catálogos escolhidos), `catalogo_ativo.json`, `interface.json`, `tema.json`, `idioma.json`, `tutorial.json`, `historico.json`, `kits.json`, `preferencias.json`, `perfis_instalacao_personalizados.json` e `cofre_senhas.json` (somente sal, parâmetros e verificador — nunca a senha mestra), além de `logs`, `backups` e `icones` (cache de ícones automáticos `auto-*.png`). As senhas dos compactados no catálogo e nos backups são tokens `enc:v1:…`; não há senhas em texto simples nesses arquivos. O aplicativo não envia esses dados para a internet; a única consulta externa é a verificação de atualizações, quando você a solicita.

## Requisitos

- **Para usar o executável:** Windows 10 ou 11 x64. Python, Pillow, 7-Zip, `cryptography` (AES-256-GCM) e `argon2-cffi` (Argon2id) já estão incluídos. Alguns instaladores podem pedir permissão de administrador (UAC), acesso à internet ou reinicialização.
- **Para rodar a partir do código:** Python 3.10 ou superior com Tkinter, Pillow 10 ou superior, `cryptography` 44 ou superior e `argon2-cffi` 23 ou superior (`pip install -r requirements.txt`). O motor 7-Zip x64 do projeto fica em `vendor/7zip`.
- **Para gerar o executável:** Python x64, pacotes de `requirements-build.txt` (Pillow, PyInstaller, `cryptography`, `argon2-cffi` e suas dependências) e uma instalação oficial do 7-Zip x64 — detectada em `Program Files` ou indicada com `--sevenzip`.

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

O executável fica em `dist\onefile\CentralInstalacao.exe` e o pacote `CentralInstalacao-1.3.3-onefile.zip` é criado na raiz do projeto. O build também gera `dist\onefile\Licencas`, o aviso `THIRD_PARTY_NOTICES.txt` e o `build_manifest.json` (que inclui as versões de `cryptography` e `argon2-cffi`). Para uma versão de diagnóstico com console, use `python compilar.py --mode onedir --console`.

A versão exibida no título da janela, no selo do cabeçalho e no manifesto do build vem de `VERSION`, em [`central_instalacao_visual.py`](central_instalacao_visual.py). O pacote gerado aceita `CentralInstalacao.exe --self-test` para validar perfis, motor 7-Zip, extração com senha, extração de ícone real e o cofre AES-256-GCM + Argon2id (`vault_aes_argon2` e `icon_extraction`).

### Estrutura do projeto

| Caminho | Responsabilidade |
| --- | --- |
| [`central_instalacao_visual.py`](central_instalacao_visual.py) | Janela principal, catálogo, fila, instalação, tradução, interface dupla, tutorial/trava, tour guiado travado, cofre e diálogos |
| [`SECURITY.md`](SECURITY.md) | Política de segurança: versões suportadas, escopo, relato privado de vulnerabilidades, divulgação coordenada e modelo de segurança |
| [`textos_131.py`](textos_131.py) | Textos PT-BR/EN novos da 1.3.1: tutorial Avançado, cofre de senhas, desbloqueio e avisos |
| [`cripto_senhas.py`](cripto_senhas.py) | Cofre de senhas: Argon2id, AES-256-GCM, tokens `enc:v1:`, normalização/migração de catálogo e backups |
| [`icones_aplicativos.py`](icones_aplicativos.py) | Extração de ícones reais de EXE/MSI via Windows API, prioridade de origem e cache PNG atômico |
| [`textos_130.py`](textos_130.py) | Textos PT-BR/EN da versão 1.3.0: interface, configuração, perfis, pré-voo, histórico, backups, kits, catálogos e relatórios |
| [`servicos_130.py`](servicos_130.py) | Serviços de pré-voo, simulação, backups, relatório (HTML/Markdown/JSON), hashes e consulta à release mais recente |
| [`tutorial_central.py`](tutorial_central.py) | Conteúdo do tutorial completo (12 seções), do tutorial Avançado (15 seções) e do tour guiado em Português (Brasil) e Inglês |
| [`interface_central.py`](interface_central.py) | Paletas fixas, contraste, fontes e componentes desenhados em Canvas |
| [`perfis_instalacao.py`](perfis_instalacao.py) | Biblioteca e backend de reconhecimento de instaladores; o editor visual fica na janela principal |
| [`runtime_recursos.py`](runtime_recursos.py) | Motor 7-Zip embutido, subprocessos, licenças e autoteste |
| [`compilar.py`](compilar.py) | Build Windows com PyInstaller |
| [`assets/`](assets) | Ícone da marca em ICO e PNG |
| [`docs/`](docs) | Capturas reais da interface usadas nesta página |
| [`tests/`](tests) | Testes de contrato, traduções, cofre (AES/Argon2id), ícones, serviços, contraste e interface |
| [`vendor/7zip/`](vendor/7zip) | Motor 7-Zip x64 e DLL |
| [`third_party_licenses/`](third_party_licenses) | Textos de licença de terceiros |

## Segurança e limitações

> **Política de segurança:** consulte [SECURITY.md](SECURITY.md) para versões suportadas, escopo, relato privado de vulnerabilidades e divulgação coordenada. **Não publique detalhes exploráveis em issues públicas** — use o relato privado de vulnerabilidades do GitHub (`Security → Report a vulnerability`).

- As senhas dos arquivos compactados são protegidas por **AES-256-GCM + Argon2id** e gravadas como tokens `enc:v1:…` no catálogo e nos backups. A chave de 256 bits é derivada da senha mestra e existe apenas na memória durante a sessão; a senha mestra **não é armazenada** e **não pode ser recuperada**. Se você esquecê-la, as senhas salvas não poderão ser descriptografadas — guarde-a em local seguro (gerenciador de senhas ou cofre físico).
- O cofre protege os dados **em repouso** contra leitura casual dos arquivos JSON. Ele não protege contra malware, keylogger, captura de tela ou outro processo rodando com sua conta enquanto o app está aberto/desbloqueado; durante a execução de um item, a senha descriptografada existe na memória do processo, como qualquer senha digitada. Feche a Central para descartar a chave em memória.
- Para usar o catálogo/backups em outro computador ou perfil, copie também `cofre_senhas.json` e leve a senha mestra; sem esse arquivo os tokens não podem ser decifrados. Proteja a pasta `%LOCALAPPDATA%\CentralInstalacaoVisual` e seus backups: os backups novos estão cifrados, mas ainda contêm caminhos e configurações. O arquivo `cofre_senhas.json` guarda apenas sal, parâmetros e verificador — nunca a senha mestra nem a chave.
- Ao relatar um problema, use **Sobre → Copiar diagnóstico**: o texto não inclui senhas nem caminhos pessoais. Logs, simulação, visualizador, relatórios e kits também não exibem senhas.
- Relatórios de execução e logs podem conter caminhos locais dos arquivos e registros das ações; compartilhe apenas com quem deve vê-los. Os relatórios calculam SHA-256 apenas dos arquivos de origem que ainda existem.
- O app executa os instaladores escolhidos por você. Ele **não é um antivírus** e não verifica a segurança dos arquivos. Use apenas arquivos de origem confiável.
- Um perfil reconhecido não garante que uma versão futura do instalador aceite os mesmos argumentos. Confira o log e o resultado de cada execução; o gerenciador de perfis permite ajustar ou criar perfis personalizados.
- A verificação de atualizações consulta a API pública do GitHub somente quando solicitada e apenas abre a página da release no navegador; ela não baixa nem instala arquivos.
- Revise os itens importados de um backup ou de outro catálogo: os caminhos salvos podem não existir neste computador. Ao alternar catálogos, o catálogo atual é salvo antes da troca.
- A interface foi pensada para escalas de tela de até 250%. Acima disso, ela limita a escala do conteúdo para manter os controles acessíveis.
- Os avisos de terceiros acompanham o projeto em [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt) e na pasta [`third_party_licenses/`](third_party_licenses).

## Contribuindo

Sugestões e correções são bem-vindas. Abra uma [Issue](https://github.com/Miguel156/Automate-Installation-Center/issues) ou envie um Pull Request descrevendo o problema e como testar a mudança. Antes de enviar, rode `python -m unittest discover -s tests -v`. **Para vulnerabilidades de segurança, não abra issue pública**: siga a [Política de Segurança](SECURITY.md) e use o relato privado do GitHub.

## Licença

Distribuído sob a licença [MIT](LICENSE). © 2026 Miguel156.

*Este projeto foi desenvolvido com o auxílio de inteligência artificial.*
