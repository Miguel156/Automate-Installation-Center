# Política de Segurança / Security Policy

**Projeto:** Central de Instalação  
**Repositório:** https://github.com/Miguel156/Automate-Installation-Center  
**Versão da política:** 1.0  
**Idiomas:** Português (Brasil) e Inglês

Esta política define como vulnerabilidades de segurança devem ser relatadas, o que está no escopo de pesquisa, como o projeto trata os relatos e quais são as práticas de segurança e as limitações conhecidas. Ela se aplica ao código, aos builds oficiais e aos ativos publicados neste repositório.

---

## Português (Brasil)

### 1. Versões suportadas

| Versão | Suporte a correções de segurança |
| --- | --- |
| **1.3.1** (ou versão estável mais recente) | Sim |
| **< 1.3.1** | Não — atualize para a versão mais recente |

Correções de segurança são publicadas na versão estável mais recente. A versão 1.3.0 e anteriores não recebem mais correções. Sempre que possível, a correção também é documentada em uma GitHub Security Advisory (GHSA).

### 2. Como relatar uma vulnerabilidade

**Não abra uma issue pública, Pull Request, discussão ou comentário com detalhes de uma vulnerabilidade ainda não corrigida.** Use o **relato privado de vulnerabilidades do GitHub**:

- Acesse: https://github.com/Miguel156/Automate-Installation-Center/security/advisories/new
- Ou, no repositório, vá em **Security → Report a vulnerability** (em português, **Segurança → Relatar uma vulnerabilidade**).

Se o canal privado não estiver disponível para você, abra uma issue pública curta dizendo apenas que deseja relatar um problema de segurança e aguarde contato privado; **não inclua detalhes técnicos, PoC ou dados sensíveis na issue**.

Inclua no relato, quando possível:

- componente, arquivo, versão ou commit afetado;
- descrição do problema e impacto de segurança;
- passos para reproduzir ou PoC **não destrutivo**, usando dados sintéticos e uma cópia/VM sua;
- ambiente (versão do Windows, versão da Central, dependências relevantes);
- se o problema já é público ou foi explorado;
- sugestão de correção, se tiver;
- preferência de crédito ou anonimato.

**Nunca envie** senha mestra, senhas reais de compactados, arquivos `cofre_senhas.json`, tokens `enc:v1:…` reais, catálogos/backups com dados seus ou de terceiros, logs com caminhos pessoais sem redação ou qualquer outro segredo. Use dados de teste e redija logs antes de anexar.

Relatos em **português ou inglês** são bem-vindos.

### 3. Escopo

Estão dentro do escopo, entre outros:

- **Cofre de senhas:** falhas em AES-256-GCM ou no uso de nonces; reutilização de nonce; enfraquecimento ou manipulação dos parâmetros de Argon2id; falha de autenticação/corrupção de tokens; bypass do verifier ou do estado bloqueado; exposição de senha mestra, chave derivada ou senha em texto simples em catálogo, backups, logs, simulação, relatórios, diagnóstico, cache, memória compartilhada ou arquivos temporários; migração que grave senha em texto simples, perca dados ou permita troca maliciosa de cofre;
- **Execução local:** injeção de comandos/argumentos, travessia de diretório (zip-slip/path traversal) na extração, destino fora da pasta raiz, sequestro de atalhos ou executáveis portáteis/internos, manipulação maliciosa de campos de catálogo/backup que leve a execução arbitrária ou escrita fora do diretório permitido;
- **Atualizações e rede:** adulteração da verificação de atualizações ou abertura de URL não confiável a partir de dados manipulados; o app não baixa nem instala atualizações automaticamente e só consulta o GitHub quando solicitado;
- **Build e cadeia de suprimentos:** injeção em workflows do GitHub Actions, adulteração de ativos de release, segredos ou credenciais embutidos no repositório, scripts de build que executem entrada não confiável;
- **Vazamento de segredos:** credenciais, chaves ou dados privados reais no código, histórico, logs ou artefatos publicados.

### 4. Fora de escopo

Não são considerados vulnerabilidades deste projeto, salvo quando explorados por uma falha específica da Central:

- malware, keylogger, captura de tela, leitura de memória do processo ou outro código executando com a mesma conta enquanto o app está aberto/desbloqueado;
- acesso físico ou a uma conta/administrador já comprometidos; ataques que exigem privilégios de administrador já obtidos;
- instaladores e aplicativos de terceiros executados pelo usuário — a Central **não é antivírus** e não executa análise de segurança dos arquivos;
- vulnerabilidades no Windows, 7-Zip, Pillow, `cryptography`, `argon2-cffi`, Python, Tkinter ou GitHub que não envolvam uso inseguro pelo projeto — relate ao fornecedor correspondente;
- senha mestra fraca, esquecida ou perdida; tentativa de força bruta contra o cofre local sem falha criptográfica; ausência de recuperação da senha mestra é uma decisão de segurança documentada;
- engenharia social, spam, negação de serviço volumétrica ou esgotamento de recursos que dependa apenas de arquivos enormes ou loops locais;
- ausência de uma prática recomendada sem impacto de segurança demonstrável;
- caminhos locais ou nomes de arquivos em logs/relatórios, que são documentados e ficam sob controle do usuário;
- versões anteriores à 1.3.1.

### 5. Processo de resposta e divulgação coordenada

O projeto é mantido por um único desenvolvedor, em regime de melhor esforço:

- **Confirmação de recebimento:** meta de até 5 dias úteis.
- **Avaliação inicial e triagem:** meta de até 10 dias úteis; problemas complexos podem exigir mais tempo, e o relator será mantido informado.
- **Correção:** prioridade para vulnerabilidades críticas; a correção é publicada na versão estável mais recente e, quando aplicável, registrada em uma GitHub Security Advisory (GHSA). Um CVE pode ser solicitado pelo GitHub quando apropriado.
- **Divulgação coordenada:** pedimos que o relator não publique detalhes exploráveis antes de decorridos **90 dias corridos** do relato ou do lançamento da correção, o que ocorrer primeiro. Se a correção demorar mais, o prazo será combinado com o relator. Divulgação pública será feita por aviso no repositório/release com crédito ao relator, salvo se ele preferir anonimato.

Não há programa de recompensas (bug bounty) nem pagamento por relatos. Agradecemos a pesquisa responsável e damos crédito quando desejado.

### 6. Pesquisa de segurança e salvo-conduto

Pesquisa de boa-fé é bem-vinda, desde que:

- você teste apenas em seus próprios arquivos, contas, máquinas ou cópias (idealmente uma VM/ambiente isolado);
- não acesse dados, contas ou sistemas de terceiros;
- não cause indisponibilidade, perda de dados ou dano;
- não pratique engenharia social, coação ou ameaça de divulgação;
- interrompa o teste e relate imediatamente ao identificar risco a terceiros;
- cumpra a legislação aplicável.

Para pesquisa conduzida de boa-fé e em conformidade com esta política, o projeto não pretende iniciar ações legais nem apresentar reclamação. Esta política não autoriza testes contra GitHub, Microsoft, fornecedores de terceiros ou qualquer sistema que não seja de sua propriedade, e não substitui os termos desses terceiros.

### 7. Práticas de segurança e modelo de ameaças do projeto

- **Aplicativo desktop local para Windows 10/11 x64.** Não há servidor próprio, conta online, telemetria nem coleta de dados. A única comunicação externa é a verificação manual de atualizações na API pública do GitHub, que apenas exibe notas e abre a página da release no navegador; nada é baixado ou instalado automaticamente pelo app.
- **Cofre de senhas (1.3.1):** AES-256-GCM com chave de 256 bits derivada por Argon2id (64 MiB, 3 iterações, 4 fluxos, sal de 16 bytes) a partir de uma senha mestra escolhida pelo usuário (mínimo 8 caracteres). Cada senha usa nonce aleatório de 96 bits e dado associado próprio e é gravada como token `enc:v1:…`. O arquivo `cofre_senhas.json` armazena apenas versão, parâmetros, sal e verificador; **a senha mestra e a chave não são gravadas em disco**. A chave existe somente na memória durante a sessão. Enquanto o cofre está bloqueado, salvar preserva os tokens e não grava texto simples. Ao criar o cofre, catálogo e backups locais antigos em texto simples são migrados para tokens. Não há recuperação da senha mestra: se esquecida, as senhas salvas não poderão ser lidas.
- **Limitações do cofre:** protege os dados em repouso contra leitura casual de arquivos JSON; **não** protege contra malware/keylogger/captura de tela em uma sessão desbloqueada. Durante a execução de um item, a senha descriptografada existe na memória do processo, como qualquer senha digitada. Para levar dados a outro computador, copie também `cofre_senhas.json` e leve a senha mestra.
- **Sem segredos no repositório:** chaves, tokens, senhas reais e dados pessoais não devem ser commitados. O repositório mantém secret scanning e push protection habilitados no GitHub.
- **Dependências e licenças:** o executável empacota Pillow, `cryptography`, `argon2-cffi`/`cffi`/`pycparser`, o bootloader PyInstaller e o motor 7-Zip x64; os textos de licença acompanham `THIRD_PARTY_NOTICES.txt` e `third_party_licenses/`. Dependências são atualizadas quando há correções de segurança relevantes.
- **Testes e releases:** o CI executa os testes unitários em Windows com Python 3.10 e 3.12 a cada push/PR em `main`. Releases oficiais são geradas pelo mantenedor a partir do código marcado com tag e publicadas com hashes SHA-256 dos ativos. Verifique os hashes antes de executar um download; não use builds de terceiros não oficiais.
- **Dados locais:** catálogo, backups, logs, histórico, kits, perfis, preferências, cache de ícones e cofre ficam em `%LOCALAPPDATA%\CentralInstalacaoVisual`. Logs, simulação, relatórios e diagnóstico não exibem senhas, mas podem conter caminhos locais; redija antes de compartilhar. O diagnóstico copiado não inclui senhas nem caminhos pessoais.
- **Limites do aplicativo:** a Central executa instaladores escolhidos por você e não verifica a segurança deles; mantenha o Windows e as dependências atualizados e use apenas arquivos de origem confiável.

### 8. Alterações nesta política

Esta política pode ser atualizada para refletir novos recursos, mudanças de processo ou requisitos legais. A versão vigente é sempre a deste arquivo no branch `main`; o histórico de mudanças fica no Git.

---

## English

### 1. Supported versions

| Version | Security fixes |
| --- | --- |
| **1.3.1** (or the latest stable release) | Yes |
| **< 1.3.1** | No — upgrade to the latest version |

Security fixes are published in the latest stable release. Version 1.3.0 and earlier are no longer supported. When applicable, the fix is also documented in a GitHub Security Advisory (GHSA).

### 2. Reporting a vulnerability

**Do not open a public issue, Pull Request, discussion or comment with details of an unfixed vulnerability.** Use GitHub **private vulnerability reporting**:

- Open: https://github.com/Miguel156/Automate-Installation-Center/security/advisories/new
- Or, in the repository, go to **Security → Report a vulnerability**.

If the private channel is unavailable to you, open a short public issue saying only that you wish to report a security problem and wait for private contact; **do not include technical details, a PoC or sensitive data in the issue**.

Please include, when possible:

- affected component, file, version or commit;
- description and security impact;
- non-destructive reproduction steps or PoC using synthetic data on your own machine/VM copy;
- environment (Windows version, app version, relevant dependencies);
- whether the issue is already public or exploited;
- suggested fix, if any;
- credit preference or anonymity.

**Never send** the master password, real archive passwords, real `cofre_senhas.json`, real `enc:v1:…` tokens, your or third-party catalogs/backups, unredacted logs with personal paths, or any other secret. Use test data and redact logs before attaching.

Reports in **Portuguese or English** are welcome.

### 3. Scope

In scope includes:

- **Password vault:** flaws in AES-256-GCM or nonce usage; nonce reuse; weakening or tampering with Argon2id parameters; token authentication/corruption; verifier or locked-state bypass; exposure of master password, derived key or plain-text password in catalogs, backups, logs, simulation, reports, diagnostics, cache, shared memory or temporary files; migration that writes plain text, loses data or allows malicious vault swapping;
- **Local execution:** command/argument injection, path traversal/zip-slip during extraction, destination outside the root folder, shortcut or portable/inner executable hijacking, malicious catalog/backup fields leading to arbitrary code execution or writes outside the allowed directory;
- **Updates and network:** tampering with update checking or opening an untrusted URL from manipulated data; the app never downloads or installs updates automatically and only contacts GitHub when requested;
- **Build and supply chain:** GitHub Actions workflow injection, release asset tampering, secrets or credentials embedded in the repository, build scripts executing untrusted input;
- **Secret leakage:** real credentials, keys or private data in code, history, logs or published artifacts.

### 4. Out of scope

Not considered vulnerabilities in this project unless reachable through a specific app flaw:

- malware, keyloggers, screen capture, process-memory scraping or other code running under the same account while the app is open/unlocked;
- physical access or an already compromised account/administrator; attacks requiring administrator privileges already obtained;
- installers and third-party applications run by the user — Installation Center **is not an antivirus** and does not perform security analysis of those files;
- vulnerabilities in Windows, 7-Zip, Pillow, `cryptography`, `argon2-cffi`, Python, Tkinter or GitHub not involving insecure use by this project — report them upstream;
- weak, forgotten or lost master password; local brute force without a cryptographic flaw; lack of master-password recovery is a documented security decision;
- social engineering, spam, volumetric denial of service, or resource exhaustion relying only on huge files or local loops;
- missing best practice without demonstrable security impact;
- local paths or file names in logs/reports, which are documented and under user control;
- versions older than 1.3.1.

### 5. Response process and coordinated disclosure

The project is maintained by a single developer on a best-effort basis:

- **Receipt acknowledgment:** target within 5 business days.
- **Initial assessment and triage:** target within 10 business days; complex issues may take longer, and the reporter will be kept informed.
- **Fix:** critical vulnerabilities take priority; the fix is published in the latest stable version and, where applicable, recorded in a GitHub Security Advisory (GHSA). A CVE may be requested through GitHub when appropriate.
- **Coordinated disclosure:** we ask reporters not to publish exploit details before **90 calendar days** from the report or from the fix release, whichever comes first. If the fix takes longer, a deadline will be agreed with the reporter. Public disclosure will be made in a repository/release notice with credit to the reporter unless they prefer anonymity.

There is no bug bounty or payment for reports. Responsible research is appreciated and credit is given when desired.

### 6. Security research and safe harbor

Good-faith research is welcome as long as you:

- test only your own files, accounts, machines or copies (preferably an isolated VM/environment);
- do not access third-party data, accounts or systems;
- do not cause unavailability, data loss or damage;
- do not use social engineering, coercion or disclosure threats;
- stop testing and report immediately if you identify risk to third parties;
- comply with applicable law.

For good-faith research conducted in compliance with this policy, the project does not intend to pursue legal action or file a complaint. This policy does not authorize testing against GitHub, Microsoft, third-party vendors or any system you do not own, and does not replace their terms.

### 7. Security practices and threat model

- **Local Windows 10/11 x64 desktop application.** There is no project server, online account, telemetry or data collection. The only external communication is manual update checking against the public GitHub API, which displays notes and opens the release page in the browser; the app never downloads or installs updates automatically.
- **Password vault (1.3.1):** AES-256-GCM with a 256-bit key derived by Argon2id (64 MiB, 3 iterations, 4 lanes, 16-byte salt) from a user-chosen master password (minimum 8 characters). Each password uses a random 96-bit nonce and its own associated data and is stored as an `enc:v1:…` token. `cofre_senhas.json` stores only version, parameters, salt and verifier; **the master password and key are never written to disk**. The key exists only in memory during the session. While the vault is locked, saving preserves tokens and never writes plain text. Creating the vault migrates older plain-text catalogs and local backups to tokens. There is no master password recovery: if forgotten, saved passwords cannot be read.
- **Vault limitations:** it protects data at rest against casual reading of JSON files; it does **not** protect against malware/keyloggers/screen capture in an unlocked session. While an item runs, the decrypted password exists in process memory, like any typed password. To move data to another computer, also copy `cofre_senhas.json` and bring the master password.
- **No secrets in the repository:** keys, tokens, real passwords and personal data must not be committed. The repository has GitHub secret scanning and push protection enabled.
- **Dependencies and licenses:** the executable bundles Pillow, `cryptography`, `argon2-cffi`/`cffi`/`pycparser`, the PyInstaller bootloader and the x64 7-Zip engine; license texts accompany `THIRD_PARTY_NOTICES.txt` and `third_party_licenses/`. Dependencies are updated when relevant security fixes are available.
- **Tests and releases:** CI runs unit tests on Windows with Python 3.10 and 3.12 on every push/PR to `main`. Official releases are built by the maintainer from tagged code and published with SHA-256 hashes of the assets. Verify the hashes before running a download; do not use unofficial third-party builds.
- **Local data:** catalogs, backups, logs, history, kits, profiles, preferences, icon cache and vault live under `%LOCALAPPDATA%\CentralInstalacaoVisual`. Logs, simulation, reports and diagnostics never display passwords, but may contain local paths; redact before sharing. Copied diagnostics exclude passwords and personal paths.
- **Application limits:** Installation Center runs installers chosen by you and does not verify their safety; keep Windows and dependencies updated and use only trusted source files.

### 8. Policy changes

This policy may be updated to reflect new features, process changes or legal requirements. The current version is always this file on the `main` branch; change history is in Git.
