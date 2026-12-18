# Installation Center

[![Latest release](https://img.shields.io/github/v/release/Miguel156/Automate-Installation-Center?display_name=tag&style=flat-square)](https://github.com/Miguel156/Automate-Installation-Center/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-0B6B66?style=flat-square)](LICENSE)
[![Windows 10 and 11](https://img.shields.io/badge/Windows-10%20%7C%2011-0B6B66?style=flat-square&logo=windows&logoColor=white)](#requirements)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-0B6B66?style=flat-square&logo=python&logoColor=white)](#development)
[![Tests](https://github.com/Miguel156/Automate-Installation-Center/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Miguel156/Automate-Installation-Center/actions/workflows/tests.yml)

**Install, extract and organize your programs on Windows in one place — now with Basic and Advanced interfaces, a dedicated Advanced interface tutorial, a fixed and locked guided tour with red, non-blinking highlight boxes, automatic application icons, an AES-256-GCM + Argon2id password vault, search and filters, editable profiles, history, simulation, labeled backups, kits and reports.**

[Português (Brasil)](README.md) | **English**

![Installation Center in light theme with English interface](docs/preview-en.png)

| Light | Dark |
| :---: | :---: |
| ![Installation Center light theme, Advanced interface with automatic icons](docs/preview-light.png) | ![Installation Center dark theme, Advanced interface](docs/preview-dark.png) |

The dedicated tutorial explains the Advanced interface in detail, and its window stays fixed and locked above the app while reading:

![Advanced interface tutorial in Portuguese](docs/preview-tutorial-advanced.png)

## At a glance

| | |
| --- | --- |
| **Version** | 1.3.3 |
| **Platform** | Windows 10 and 11 (x64) |
| **Interface** | Python + Tkinter |
| **Modes** | Basic (essentials) and Advanced (full), with a header selector |
| **Themes** | Light and Dark, with fixed palettes |
| **Languages** | Portuguese (Brazil) and English |
| **Password vault** | AES-256-GCM + Argon2id (master password chosen by you) |
| **Distribution** | `CentralInstalacao.exe` (single file) |
| **License** | MIT |

**Installation Center** brings EXE/MSI installers, archives and portable programs together in one catalog. It runs silent installations, extracts password-protected packages, creates shortcuts and keeps a queue with progress, logs and history. The executable is self-contained: no Python, Pillow or 7-Zip installation is required on the destination computer.

## Features

- **EXE and MSI installation** — runs installers with configurable silent arguments; for MSI it uses silent or passive mode with a detailed log.
- **Archive extraction** — `.zip`, `.7z`, `.rar`, `.tar`, `.gz`, `.bz2` and `.xz`, including password-protected files, using the built-in 7-Zip engine.
- **Installer profiles** — recognizes known files (7-Zip, WinRAR, VLC, Chrome and more) and suggests the right arguments. The profile manager can create, edit, duplicate, import, export and restore profiles without editing JSON by hand.
- **Two interfaces** — Basic shows only the essentials; Advanced reveals filters, sorting, compact list, catalog path, visible log and the Tools menu. Your choice is saved.
- **Dedicated Advanced interface tutorial** — a detailed guide in 15 sections, in Portuguese and English, covering the action bar and Tools menu, search/filters/sorting, cards and compact list, Basic vs Advanced configuration, profiles, batch registration, preflight, history, simulation, logs, backups, kits, multiple catalogs, updates, shortcuts and the password vault. Open it from **More options → Help → Advanced interface tutorial…** or the Help dialog button (`F1`). Its window cannot be resized or moved, stays on top and blocks the main window until closed.
- **Automatic application icons** — Advanced cards extract the real icon of `.exe`/`.msi` installers, an already extracted portable executable or the inner executable using the Windows API and cache it in `icones/auto-*.png`. A custom icon you choose takes priority; when no icon can be extracted, the EXE/MSI/ZIP badge remains as fallback. Nothing runs to read the icon.
- **Encrypted password vault** — archive passwords are protected by **AES-256-GCM** with an **Argon2id**-derived key (64 MiB, 3 iterations, 4 lanes) from a master password of at least 8 characters that you define. The master password is never stored and cannot be recovered; the key exists in memory only for the session. Catalog, backups and older plain-text files are migrated to `enc:v1:…` tokens.
- **Catalog search, filters and sorting** — live search by name, description, source, profile, status or type; filters All, Ready, Errors, Selected, EXE/MSI and Archives; sort by Default, Name, Status or Type; Cards or Compact list view.
- **Basic and Advanced configuration levels** — name, source, action, destination and arguments are always at hand; password, portable executable, shortcuts, icon and inner folder sit behind “Show advanced options” in Basic and are already open in Advanced.
- **Add folder and batch registration** — scans a folder with several installers and archives, shows a batch summary with suggested profiles and lets you apply suggested arguments, review one by one or configure later.
- **Preflight before running** — checks source, format, action, destination, permissions, free space, inner folder and shortcut settings; errors block the queue and warnings let you continue knowingly. Cards flag missing sources or unconfigured destinations.
- **Queue and monitoring** — processes items in order with progress, stop after current item and live logging.
- **Execution history** — date, item, action, result, duration, exit code and log link; filter by success/error, retry only failed items, copy details and clear history.
- **Queue simulation** — shows what would run: EXE commands with arguments, MSI commands with the options the app adds, extraction destinations and shortcuts — without running anything or revealing passwords.
- **Log viewer** — opens the latest log or one selected in history, with search and Next match, Copy all, Save as and Open folder.
- **Exportable execution report** — HTML, Markdown or JSON with summary, items, actions, results, duration, exit code, message, source, log and SHA-256 hashes of available source files.
- **Automatic backups center** — lists up to 20 automatic backups with date, reason, item count and preview; restores a specific backup, opens the folder and creates labeled manual backups. The quick “Restore latest backup” is still available.
- **Saved kits and groups** — save selections as “Office Kit” or “Dev Kit”, apply with one click, rename, delete and export/import as JSON.
- **Multiple catalogs** — “Open catalog…” and “Save catalog as…” separate Work, Personal or any other set; the active catalog is remembered.
- **Update checking** — queries the latest GitHub release, compares it with the current version and shows release notes with a button to open the download page in your browser. It never downloads or installs automatically and reports offline failures gracefully.
- **Keyboard and accessibility** — visible focus, tooltips on main controls, `Ctrl+F` to search, arrow keys to move through cards, `Space` to select/unselect and `Enter` to configure the active card, in addition to the earlier shortcuts.
- **Complete tutorial, Advanced tutorial and guided tour** — on first launch a welcome box presents every feature and asks whether you want the 7-step guided tour that highlights controls. The complete tutorial (12 sections, including 1.3.3 news), the dedicated Advanced interface tutorial (15 sections) and the tour work in Portuguese and English. The guided tour — started from either the complete or the Advanced tutorial — keeps its card fixed, locked and on top, and it cannot be moved or resized until you finish or click Exit tutorial; the highlight boxes around the target are red and remain stable, without blinking.
- **Context-aware More options** — Catalog, Selected item (with the program name), Tools (Advanced interface) and Help groups; incompatible actions are disabled with no selection or while the queue runs, and Remove is highlighted as a danger action.
- **Card context menu** — right-click to configure, open item folder, show source file location, copy source path, create shortcuts, move up/down and remove.
- **Shortcuts, Help and About** — `F1` shows shortcuts; About includes version, license, repository, issues, update checking, third-party licenses and a copyable diagnostic without passwords or personal paths.
- **Undo removal and status feedback** — `Ctrl+Z` or Undo restores the last removed item to its original position; each action reports its result in the status bar and may offer quick actions such as Open folder or Retry failures.
- **Two fixed themes and bilingual UI** — Light and Dark with the same visual identity, in Portuguese and English.
- **No surprises when adding** — nothing runs just by registering a file. Running the queue always goes through preflight and your confirmation.

## What's new in version 1.3.3

### Red, non-blinking guided tour highlight boxes

During the guided tour, the four borders that outline the explained control are now **red** — `#D32F2F` in the light theme and `#FF5252` in the dark theme — with 4 px thickness, to draw more attention to the target.

The blinking was fixed at its root: the position and `lift` of the frames are only applied when the target or its coordinates change. Previously, every 120 ms the app reapplied geometry, `deiconify` and `lift` on the four highlight windows, making the borders blink nonstop. Now, during the same step, no redraw or `lift` is repeated; the borders stay still and stable while the tour waits for the user's action. The position cache is refreshed when the step changes, when the target moves, and is cleared when leaving the tour or rebuilding the UI.

- Applies to every step and both themes, in tours started from the **Installation Center tutorial** and the **Advanced interface tutorial**. The card lock and main-window blocking from 1.3.2 keep working.
- The complete tutorial now has **12 sections per language** (new section “What's new in version 1.3.3: red, non-blinking highlight boxes”); the dedicated Advanced interface tutorial still has **15 sections** and mentions the red, stable boxes.
- The security policy in [`SECURITY.md`](SECURITY.md) (version 1.2) now lists **1.3.3** as supported; 1.3.2 and earlier no longer receive fixes.
- Validation: with the step settled, instrumented counters for `deiconify`, `lift` and `geometry` on the four frames recorded **zero calls** for 1.5 s while idle (previously reapplied every 120 ms); red colors were verified in light and dark themes, and the card lock still reverts move attempts.

| Guided tour — red boxes (PT) | Guided tour — red boxes (EN) |
| :---: | :---: |
| ![Guided tour with red highlight boxes](docs/preview-tour.png) | ![Guided tour with red highlight boxes in English](docs/preview-tour-en.png) |

## What's new in version 1.3.2

### Fixed and locked guided tour in both flows

Version 1.3.1 made the tutorial windows (general and Advanced) fixed and locked, but the **guided tour** card could still be dragged by its title bar. Version 1.3.2 fixes this for both paths that start the tour — the **Installation Center tutorial** (general) and the **Advanced interface tutorial** — which use the same 7-step tour.

- The **Guided tutorial** card cannot be dragged or resized. The target position for the current step is stored and continuously reapplied (every 120 ms), using `SetWindowPos` on Windows to resist dragging and reacting immediately (15 ms) to any move/resize event. The window stays on top (`-topmost`), with focus and `grab_set`.
- The main window is disabled (`-disabled`) and does not accept clicks during the tour, as before; now the card itself is also immovable.
- The card is released only when **finishing the last step (Finish)** or **exiting the tutorial** through **Exit tutorial**, `Esc` or the close button (`X`). On exit, highlights are removed, the main window is re-enabled and the status confirms.
- The app still repositions the card automatically near the highlighted control on each step — including in the Advanced interface, so it does not cover the target — but the user cannot move it; if you try to drag it, the card returns to the current step position within milliseconds.
- In 1.3.2, the complete tutorial reached **11 sections per language** (section “What's new in version 1.3.2: fixed and locked guided tour”); 1.3.3 added the 12th section, and the dedicated Advanced interface tutorial still has **15 sections**, with updated text about the tour lock.
- In 1.3.2, the security policy in [`SECURITY.md`](SECURITY.md) (version 1.1) listed **1.3.2** as supported; 1.3.3 updated the policy to version 1.2 and **1.3.3**.

| Guided tour (PT) | Guided tour (EN) |
| :---: | :---: |
| ![Guided tour with fixed and locked card](docs/preview-tour.png) | ![Guided tour with fixed and locked card in English](docs/preview-tour-en.png) |

Validation covers both flows: attempts to move and resize the card through Tk and `SetWindowPos`, main-window blocking, finishing with **Finish** and exiting with **Exit tutorial**.

## What's new in version 1.3.1

### Dedicated Advanced interface tutorial, with a fixed and locked window

The Advanced interface has its own detailed tutorial, independent from the complete tutorial. It has **15 sections in each language** and explains, with usage examples:

- the action bar and **Tools** menu, including when each command becomes available;
- live search, combined filters (All, Ready, Errors, Selected, EXE/MSI, Archives), sorting and the result counter;
- full cards, **Compact list**, the profile badge and automatic/custom icons;
- the **Basic and Advanced options** of configuration: what appears in both interfaces, what sits behind “Show advanced options” and how inner folder, portable executable and shortcuts behave;
- installer profiles and the **Profile manager**, folder batch registration, preflight, queue, safe stop, history, **Retry failures** and HTML/Markdown/JSON reports;
- simulation and the **Log viewer**, automatic/manual backups, kits, multiple catalogs and update checking;
- the **password vault** and its impact on catalog, backups and daily use;
- keyboard shortcuts, accessibility, appearance, diagnostics and security best practices.

Open the tutorial from **More options → Help → Advanced interface tutorial…** or the **Advanced interface tutorial** button in the Help dialog (`F1`). It works in Portuguese and English, following the active language.

While the tutorial window is open, it is **fixed and locked**: it cannot be resized, stays on top (`-topmost`), keeps focus and geometry reapplied every 220 ms (with `SetWindowPos` on Windows to resist dragging), captures input (`grab_set`) and leaves the main window **disabled** (`-disabled`). This prevents the user from overlaying, moving or interacting with Installation Center while reading. The lock is removed when closing with `Esc`, the “X” or the **Close** button — and if the tutorial is closed with **Start guided tour**, the tour takes over the lock and topmost highlights. Automatic first-run tutorial behavior continues as before: it appears on first launch and afterwards only when requested. The guided tour also blocks the main window while active.

| Advanced interface tutorial (PT) | Advanced interface tutorial (EN) |
| :---: | :---: |
| ![Dedicated Advanced interface tutorial in Portuguese](docs/preview-tutorial-advanced.png) | ![Dedicated Advanced interface tutorial in English](docs/preview-tutorial-advanced-en.png) |

In 1.3.1, the complete tutorial received the section **“What's new in version 1.3.1: Advanced tutorial, icons and vault”** and reached 10 sections per language; 1.3.2 added the 1.3.2 news section (11 sections) and 1.3.3 added the red highlight box section (12 sections). The English images are in [preview-tutorial-en.png](docs/preview-tutorial-en.png) and [preview-tour-en.png](docs/preview-tour-en.png).

### Automatic application icons

Advanced interface cards now show the **real application icon** when it can be obtained. Extraction runs locally through the Windows API (`SHGetFileInfoW` and, as a fallback, `ExtractIconExW`), converting the `HICON` to a PNG RGBA image up to 64×64 with Pillow; if the color bitmap has an empty alpha channel, the icon mask is used for transparency. The original file is never modified and **nothing is executed** to read the icon.

Priority order:

1. **custom icon** chosen in the editor (PNG/JPG in `icon`), which always wins;
2. extracted portable executable (`dest/portable`), when it is an extraction action and the `.exe` already exists on disk;
3. inner installer (`dest/inner`) for “Extract and install” items, when it is an available `.exe`/`.msi`;
4. the source file itself, if it is an existing `.exe` or `.msi`;
5. if the item is an archive not yet extracted or the file has no extractable icon, the card keeps the **EXE/MSI/ZIP badge** as fallback.

Extracted PNGs are stored in `%LOCALAPPDATA%\CentralInstalacaoVisual\icones\auto-<hash>.png`, named from the resolved path, file size and modification time — the cache is reused and refreshed automatically when the installer changes. The custom icon can be removed with **Clear** in the editor so the automatic icon appears again. The icon is also checked by the executable self-test (`icon_extraction`).

### Password vault: AES-256-GCM + Argon2id

Archive passwords are no longer stored in plain text. The chosen protection is **AES-256-GCM + Argon2id**, with a master password chosen by you:

- On saving the first password (or upgrading an older catalog/backup with plain-text passwords), Installation Center asks you to **create a master password** of at least 8 characters with confirmation. Use a long, unique passphrase. The master password is never stored and cannot be recovered.
- The 256-bit key is derived with **Argon2id** — 64 MiB of memory, 3 iterations, 4 lanes, a random 16-byte salt and 32-byte output (`time_cost=3`, `memory_cost=65536`, `parallelism=4`). Each password is encrypted with **AES-256-GCM**, a random 96-bit nonce and its own associated data; the result is stored as an `enc:v1:…` token in the `password` field.
- The `cofre_senhas.json` file stores only version, algorithm, parameters, salt and a master-password verifier (also sealed with AES-GCM). It **does not** contain the master password or key. The derived key exists only in memory during the session and is discarded when Installation Center closes.
- When opening Installation Center with encrypted passwords, unlock is requested once; when running or editing an item with a password, the vault requests unlock if still locked. While locked, saving preserves existing tokens and **never writes plain-text passwords**; operations that require a password are canceled or ask for the master password.
- When creating the vault, the active catalog and older local JSON/`.bak` files (catalog, automatic backups, labeled manual backups and `.bak` copies) that still had plain-text passwords are automatically migrated to encrypted tokens. New backups, manual and automatic, are encrypted from the start; the default catalog and catalogs opened with **Save catalog as** as well.
- Logs, simulation, reports, kits and **About → Copy diagnostics** never show passwords. The decrypted password exists in process memory while the item runs, like any typed password; the vault protects data at rest, not a machine compromised by malware while the session is unlocked.
- **Keep the master password safe.** If you forget it, saved passwords cannot be read — there is no secret question, recovery key, backdoor or developer support. To move data to another computer, also copy `cofre_senhas.json` and bring the master password; the file alone decrypts nothing.

The vault is compatible with the `cryptography` (AES-GCM) and `argon2-cffi` (Argon2id) libraries, bundled into the executable. The build self-test (`--self-test`) creates a temporary vault, unlocks it, encrypts and decrypts a password and confirms that it never appears as plain text in the file or token.

| Vault creation (PT) | Vault creation (EN) |
| :---: | :---: |
| ![Password vault creation dialog in Portuguese](docs/preview-vault.png) | ![Password vault creation dialog in English](docs/preview-vault-en.png) |

## What's new in version 1.3.0

### Basic interface and Advanced interface

A new **Interface** selector in the upper-right corner offers **Basic** and **Advanced**. Interface, view and sort choices are saved in `interface.json`.

- **Basic** — simplified cards (no description, gear or profile badge), only **+ Add**, **Configure** and **More options**, a simple search field, progress bar and status bar. The log panel is hidden; More options still leads to backup, import, restore, add folder, root folder, logs and Help. Item configuration can still reveal advanced options with its own button.
- **Advanced** — full toolbars with **Item folder**, **Root folder**, **Simulate queue**, **History** and **Backups**, filters and sorting, Cards/Compact list view, root and active catalog paths, visible log with **View log**, and a **Tools** menu with simulation, history, backups, log viewer, kits, profile manager, report and updates.

| Basic interface | Advanced interface |
| :---: | :---: |
| ![Basic interface with simplified cards](docs/preview-basic-en.png) | ![Advanced interface with filters, sorting and log](docs/preview-en.png) |

The Portuguese Advanced interface is shown at the top of this page; the Portuguese Basic interface is in [preview-basic.png](docs/preview-basic.png) and the English Basic interface in [preview-basic-en.png](docs/preview-basic-en.png).

### Smart catalog: search, filters, sorting and compact list

Search acts live on name, description, source, profile, status, type and action; `Ctrl+F` focuses the field and `Esc` clears the search. In Advanced interface, filters (All, Ready, Errors, Selected, EXE/MSI, Archives) and sorting (Default manual, Name A–Z, Status, Type) combine with search. The counter shows how many items are displayed; **Select all** marks the visible results and **Select filtered** marks all filtered results at once. Compact list replaces cards with rows containing checkbox, type, name, status and actions.

![Compact list with filters and sorting](docs/preview-compact.png)

### Tiered configuration and profile manager

The configuration editor is unified and fully localized. The main section has name, description, source, action, destination, arguments, MSI silent mode and the **Identify / suggest arguments** button with the profile report. **Show advanced options** reveals inner folder, portable executable, password (with Show), custom icon and shortcuts. In Advanced interface this section starts open. The “profile without a confirmed command” notice, the choice when multiple profiles match and the compatibility details now follow the selected language.

The **Profile manager** (Tools in Advanced interface) lists built-in and custom profiles and supports **New, Edit, Duplicate, Delete, Restore default, Import and Export**. Custom profiles live in `perfis_instalacao_personalizados.json`; editing a built-in profile creates a customized version, and Restore default discards it. Advanced cards display a **Profile: name** badge when an item was recognized.

| Configuration — Basic and Advanced | Profile manager |
| :---: | :---: |
| ![Configuration with all advanced options open](docs/preview-config.png) | ![Profile manager with built-in profiles](docs/preview-profiles.png) |

### Add folder and batch registration

Beyond selecting several files in **+ Add**, **More options → Catalog → Add folder with installers…** scans the chosen folder (including subfolders) and gathers supported formats. For more than one file, a summary dialog shows file, type, suggested profile and default action; you can tick **Apply suggested profile arguments** and use **Add all**, **Review one by one** or **Configure later** (to register without applying profiles and adjust items later). Files without a profile are added as manual entries and can be configured later. Nothing runs during registration.

### Preflight, history and retry failures

Before running the queue, the app builds a detailed summary and checks:

- missing source, unsupported format, invalid action, missing/inaccessible destination, invalid inner folder and shortcuts without a valid portable executable (errors that block execution);
- existing destination, low free disk space and EXE without silent arguments (warnings that ask for confirmation to continue).

Cards visually flag missing sources and unconfigured destinations. Each executed item creates a record in **Execution history** with date, duration, exit code, message and log link. History has an all/success/error filter, Open log, Copy details, Export report and **Retry failures**, which marks only failed items from the last batch (or recent batches) that are still in the catalog. When a queue finishes with failures, the status bar also offers **Retry failures**.

![Execution history with results, duration, exit code and log](docs/preview-history.png)

### Queue simulation and log viewer

**Simulate queue** (Advanced toolbar or Tools) shows what would happen to selected items: for EXE, the command with arguments; for MSI, the `msiexec.exe` command with silent/passive mode, `/norestart` and log path; for extraction, source, destination and inner executable; and the shortcuts that would be created. Passwords appear only as “password set — hidden”. The preview is also written to the log, but nothing is executed.

The **Log viewer** opens the latest log or the log selected in history, with search and Next match, **Copy all**, **Save as…** and **Open folder**.

| Queue simulation | Log viewer |
| :---: | :---: |
| ![Preview of commands without running anything](docs/preview-simulation.png) | ![Log viewer with search, copy and save](docs/preview-log-viewer.png) |

### Automatic backups, kits and report

The **Automatic backups center** lists backups with date/time, reason (before removing, importing, changing root or restoring; also labeled manual backups), item count, file name and preview of item names. You can restore a specific backup (with a safety backup of the current catalog), create a **labeled manual backup**, open the folder and keep using the quick “Restore latest backup”. Up to 20 automatic backups rotate; labeled manual backups stay in the same folder without being discarded by that rotation.

**Kits** store the source path of a selection and can be applied with one click (items missing from the current catalog are reported), renamed, deleted, exported and imported as JSON.

The **Execution report** exports the entire history as HTML, Markdown or JSON, with summary, date, item, action, result, duration, exit code, message, log, source and SHA-256 hash of source files that still exist. The hash is marked unavailable when the file is missing.

| Automatic backups center | Saved kits |
| :---: | :---: |
| ![Automatic backups with reasons, counts and preview](docs/preview-backups.png) | ![Saved kits with apply, save, rename and export](docs/preview-kits.png) |

### Multiple catalogs, updates and accessibility

In Advanced interface, **More options → Catalog** adds **Open catalog…**, **Save catalog as…** and **Open data folder**. The active catalog is remembered in `catalogo_ativo.json`; the default remains `catalogo.json`. The file name appears in the header line “Catalog: …” next to the root folder.

**Check for updates** is available in About and in the Tools menu. The app queries the public GitHub releases API, compares the version and shows release notes with a button to open the release page in your browser. If offline or the request fails, it shows a warning and keeps working; it never downloads or installs updates automatically.

New shortcuts: `Ctrl+F` searches; `←`, `→`, `↑` and `↓` move through visible cards; `Space` selects/unselects the active card; `Enter` configures the active card. Shortcuts remain ignored in text fields and dialogs. Main controls have tooltips and visible focus.

### Updated tutorial and tour

In version 1.3.0, the complete tutorial gained the section **“What's new in version 1.3.0: Basic and Advanced interface”** and had 9 sections in each language; in 1.3.1 it reached 10, in 1.3.2 11 and in 1.3.3 12 sections. The guided tour still has 7 steps, highlighting the new controls and explaining the Advanced interface and its tools; since 1.3.2 the tour card is fixed and locked until you finish or exit the tutorial, and since 1.3.3 the highlight boxes are red and stable, without blinking. Content is loaded from [`tutorial_central.py`](tutorial_central.py) and follows the active language.

| Installation Center tutorial | Guided tour |
| :---: | :---: |
| ![Complete 1.3.3 tutorial](docs/preview-tutorial-en.png) | ![Guided tour highlighting More options with red boxes](docs/preview-tour-en.png) |

### Earlier updates

- **1.3.2** — guided tour card fixed and locked in both general and Advanced flows, released only on finish or exit tutorial; security policy updated to 1.3.2.
- **1.3.1** — dedicated Advanced interface tutorial, fixed/locked tutorial windows, automatic application icons and the AES-256-GCM + Argon2id password vault; security policy in `SECURITY.md`.
- **1.3.0** — Basic/Advanced interface, search, filters, sorting, compact list, tiered configuration, profile manager, batch registration, preflight, history, retry failures, simulation, log viewer, backups, kits, multiple catalogs, reports and update checking.
- **1.2.0** — complete tutorial on first launch, 7-step guided tour and tutorial always available in More options → Help; Portuguese images: [tutorial](docs/preview-tutorial.png) and [tour](docs/preview-tour.png).
- **1.1.0** — context-aware More options, card context menu, keyboard shortcuts, rotating automatic backups, restore, undo removal, redesigned Help and About.
- **1.0.0** — first public release with catalog, profiles, queue, extraction, shortcuts and visual identity.

## Themes and languages

The visual refresh uses its own identity in two fixed modes. There is no color picker: choose **Light** or **Dark**, and the preference is saved between runs. You can switch language between **PT** and **EN** in the header; the interface, dialogs, errors, tutorial and tour follow it. The **Interface** selector (Basic/Advanced) sits in the same area.

| Theme | Background | Surface | Text | Accent |
| --- | --- | --- | --- | --- |
| **Light** | `#F2F6F5` | `#FFFFFF` | `#102A2E` | `#0B6B66` |
| **Dark** | `#0B181B` | `#13292E` | `#ECF7F4` | `#5ED3C7` |

Text pairs are checked for **WCAG AA** contrast (minimum 4.5:1) in [`tests/test_interface_central.py`](tests/test_interface_central.py). Cards, pill buttons, rounded icons, checkboxes, selectors and lists are drawn directly in Tkinter with no extra UI libraries. The Windows title bar follows the theme.

## Usage

1. Download `CentralInstalacao.exe` from the [Releases](https://github.com/Miguel156/Automate-Installation-Center/releases/latest) page or the `CentralInstalacao-1.3.3-onefile.zip` bundle.
2. Run `CentralInstalacao.exe`. Python, Pillow, 7-Zip, `cryptography` and `argon2-cffi` are not required on the machine. On first launch it shows the complete tutorial and asks whether you want the guided tour; the **Advanced interface tutorial** is under **More options → Help**. During the tour — started from either the complete or the Advanced tutorial — the card stays fixed and locked until you finish or click **Exit tutorial**, and the red highlight boxes around the target stay stable.
3. Choose the **Basic** or **Advanced** interface in the header. You can switch whenever you want; Advanced reveals search filters, sorting, compact list, the log panel and the Tools menu.
4. Click **＋ Add** and pick installers (`.exe`, `.msi`) or archives — or use **More options → Catalog → Add folder with installers…** to register a whole folder. In the Advanced interface, cards show the real application icon when available.
5. Adjust each item: name, description, action, destination, arguments, suggested profile and advanced options (password, portable executable, shortcuts, custom icon and inner folder). When saving the first archive password, create the vault **master password** (at least 8 characters, no recovery); in later sessions the vault asks to unlock.
6. Select the programs you want (or apply a kit) and click **Install Selected**. Review the preflight summary, including any warnings, and confirm.
7. Follow the queue, progress, log and history. Use **Simulate queue** beforehand to review commands, or **Stop after current item** to interrupt safely.
8. On failures, open **History** and use **Retry failures** or **Export report…**. If needed, open **Tools → Profile manager** to adjust argument suggestions.
9. To master every feature, open **More options → Help → Advanced interface tutorial…** (or the button in the `F1` dialog). The tutorial window stays fixed and locked above the app until closed.

> Tip: `Ctrl+F` searches, arrow keys navigate, `Space` selects/unselects and `Enter` configures the active card. Right-click a card for the item menu; use **More options** for catalog actions and press `F1` for shortcuts. The status bar confirms every action and may offer **Open folder**, **Undo** or **Retry failures**.

Your data lives in `%LOCALAPPDATA%\CentralInstalacaoVisual`: `catalogo.json` (and other chosen catalogs), `catalogo_ativo.json`, `interface.json`, `tema.json`, `idioma.json`, `tutorial.json`, `historico.json`, `kits.json`, `preferencias.json`, `perfis_instalacao_personalizados.json` and `cofre_senhas.json` (salt, parameters and verifier only — never the master password), plus `logs`, `backups` and `icones` (automatic icon cache `auto-*.png`). Archive passwords in the catalog and backups are `enc:v1:…` tokens; those files contain no plain-text passwords. The app does not upload this data; the only external request is update checking when you ask for it.

## Requirements

- **To use the executable:** Windows 10 or 11 x64. Python, Pillow, 7-Zip, `cryptography` (AES-256-GCM) and `argon2-cffi` (Argon2id) are included. Some installers may require administrator permission (UAC), internet access or a restart.
- **To run from source:** Python 3.10 or newer with Tkinter, Pillow 10 or newer, `cryptography` 44 or newer and `argon2-cffi` 23 or newer (`pip install -r requirements.txt`). The project's x64 7-Zip engine is in `vendor/7zip`.
- **To build the executable:** x64 Python, `requirements-build.txt` packages (Pillow, PyInstaller, `cryptography`, `argon2-cffi` and their dependencies) and an official 7-Zip x64 installation — detected under `Program Files` or supplied with `--sevenzip`.

## Development

```powershell
git clone https://github.com/Miguel156/Automate-Installation-Center.git
cd Automate-Installation-Center
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python central_instalacao_visual.py
```

Run the tests:

```powershell
python -m unittest discover -s tests -v
```

Build the executable and distribution bundle:

```powershell
pip install -r requirements-build.txt
python compilar.py --mode onefile
```

The executable is written to `dist\onefile\CentralInstalacao.exe` and the bundle `CentralInstalacao-1.3.3-onefile.zip` is created at the project root. The build also produces `dist\onefile\Licencas`, `THIRD_PARTY_NOTICES.txt` and `build_manifest.json` (which includes the `cryptography` and `argon2-cffi` versions). For a diagnostic console build, run `python compilar.py --mode onedir --console`.

The version shown in the window title, header badge and build manifest comes from `VERSION` in [`central_instalacao_visual.py`](central_instalacao_visual.py). The generated package accepts `CentralInstalacao.exe --self-test` to validate profiles, the 7-Zip engine, password-protected extraction, real icon extraction and the AES-256-GCM + Argon2id vault (`vault_aes_argon2` and `icon_extraction`).

### Project layout

| Path | Responsibility |
| --- | --- |
| [`central_instalacao_visual.py`](central_instalacao_visual.py) | Main window, catalog, queue, installation, translation, dual interface, tutorial/lock, locked guided tour, vault and dialogs |
| [`SECURITY.md`](SECURITY.md) | Security policy: supported versions, scope, private vulnerability reporting, coordinated disclosure and security model |
| [`textos_131.py`](textos_131.py) | New 1.3.1 PT-BR/EN texts: Advanced tutorial, password vault, unlock and warnings |
| [`cripto_senhas.py`](cripto_senhas.py) | Password vault: Argon2id, AES-256-GCM, `enc:v1:` tokens, catalog/backup normalization and migration |
| [`icones_aplicativos.py`](icones_aplicativos.py) | Real EXE/MSI icon extraction via Windows API, source priority and atomic PNG cache |
| [`textos_130.py`](textos_130.py) | PT-BR/EN texts for 1.3.0: interface, configuration, profiles, preflight, history, backups, kits, catalogs and reports |
| [`servicos_130.py`](servicos_130.py) | Preflight, simulation, backups, report (HTML/Markdown/JSON), hashes and latest-release query services |
| [`tutorial_central.py`](tutorial_central.py) | Complete tutorial (12 sections), Advanced tutorial (15 sections) and guided tour content in Portuguese (Brazil) and English |
| [`interface_central.py`](interface_central.py) | Fixed palettes, contrast, fonts and Canvas-drawn components |
| [`perfis_instalacao.py`](perfis_instalacao.py) | Installer recognition library/backend; the visual editor lives in the main window |
| [`runtime_recursos.py`](runtime_recursos.py) | Embedded 7-Zip engine, subprocesses, licenses and self-test |
| [`compilar.py`](compilar.py) | Windows build with PyInstaller |
| [`assets/`](assets) | Brand icon in ICO and PNG |
| [`docs/`](docs) | Real UI screenshots used on this page |
| [`tests/`](tests) | Contract, translation, vault (AES/Argon2id), icon, services, contrast and interface tests |
| [`vendor/7zip/`](vendor/7zip) | x64 7-Zip engine and DLL |
| [`third_party_licenses/`](third_party_licenses) | Third-party license texts |

## Security and limitations

> **Security policy:** see [SECURITY.md](SECURITY.md) for supported versions, scope, private vulnerability reporting and coordinated disclosure. **Do not post exploit details in public issues** — use GitHub private vulnerability reporting (`Security → Report a vulnerability`).

- Archive passwords are protected by **AES-256-GCM + Argon2id** and stored as `enc:v1:…` tokens in the catalog and backups. The 256-bit key is derived from the master password and exists only in memory during the session; the master password is **not stored** and **cannot be recovered**. If you forget it, saved passwords cannot be decrypted — keep it somewhere safe (password manager or physical vault).
- The vault protects data **at rest** against casual reading of JSON files. It does not protect against malware, keyloggers, screen capture or another process running under your account while the app is open/unlocked; while an item runs, the decrypted password exists in process memory, like any typed password. Close Installation Center to discard the in-memory key.
- To use the catalog/backups on another computer or profile, also copy `cofre_senhas.json` and bring the master password; without that file tokens cannot be decrypted. Protect the `%LOCALAPPDATA%\CentralInstalacaoVisual` folder and its backups: new backups are encrypted but still contain paths and settings. The `cofre_senhas.json` file stores only salt, parameters and verifier — never the master password or key.
- When reporting a problem, use **About → Copy diagnostics**: the text excludes passwords and personal paths. Logs, simulation, log viewer, reports and kits also never show passwords.
- Execution reports and logs may contain local file paths and action records; share them only with the right people. Reports compute SHA-256 only for source files that still exist.
- The app runs the installers you choose. It is **not an antivirus** and does not verify file safety. Only use files from trusted sources.
- A recognized profile does not guarantee that a future installer version accepts the same arguments. Check the log and result of each run; the profile manager lets you adjust or create custom profiles.
- Update checking contacts the public GitHub API only when requested and only opens the release page in your browser; it never downloads or installs files.
- Review items imported from a backup or another catalog: saved paths may not exist on this computer. When switching catalogs, the current catalog is saved first.
- The interface is designed for display scaling up to 250%. Above that, it caps content scaling to keep controls accessible.
- Third-party notices ship in [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt) and under [`third_party_licenses/`](third_party_licenses).

## Contributing

Suggestions and fixes are welcome. Open an [Issue](https://github.com/Miguel156/Automate-Installation-Center/issues) or send a Pull Request describing the problem and how to test the change. Before submitting, run `python -m unittest discover -s tests -v`. **For security vulnerabilities, do not open a public issue**: follow the [Security Policy](SECURITY.md) and use GitHub private vulnerability reporting.

## License

Distributed under the [MIT](LICENSE) license. © 2026 Miguel156.

*This project was developed with the help of artificial intelligence.*
