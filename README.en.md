# Installation Center

[![Latest release](https://img.shields.io/github/v/release/Miguel156/Automate-Installation-Center?display_name=tag&style=flat-square)](https://github.com/Miguel156/Automate-Installation-Center/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-0B6B66?style=flat-square)](LICENSE)
[![Windows 10 and 11](https://img.shields.io/badge/Windows-10%20%7C%2011-0B6B66?style=flat-square&logo=windows&logoColor=white)](#requirements)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-0B6B66?style=flat-square&logo=python&logoColor=white)](#development)
[![Tests](https://github.com/Miguel156/Automate-Installation-Center/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Miguel156/Automate-Installation-Center/actions/workflows/tests.yml)

**Install, extract and organize your Windows programs in one place — with fixed Light and Dark themes, a complete first-run tutorial, context-aware menus, keyboard shortcuts and automatic backups.**

[Português (Brasil)](README.md) | **English**

![Installation Center in dark theme with English interface](docs/preview-en.png)

## At a glance

| | |
| --- | --- |
| **Version** | 1.2.0 |
| **Platform** | Windows 10 and 11 (x64) |
| **Interface** | Python + Tkinter |
| **Themes** | Light and Dark, with fixed palettes |
| **Languages** | English and Portuguese (Brazil) |
| **Distribution** | `CentralInstalacao.exe` (single file) |
| **License** | MIT |

**Installation Center** brings EXE/MSI installers, compressed packages and portable programs together in a single catalog. It runs silent installations, extracts password-protected archives, creates shortcuts and keeps a queue with progress and logging. The executable is self-contained: no Python, Pillow or 7-Zip needs to be installed on the destination machine.

## Features

- **EXE and MSI installation** — runs installers with configurable silent arguments; for MSI it uses silent or passive mode and writes a detailed log.
- **Archive extraction** — `.zip`, `.7z`, `.rar`, `.tar`, `.gz`, `.bz2` and `.xz`, with password support through the bundled 7-Zip engine.
- **Installer profiles** — recognizes known files (7-Zip, WinRAR, VLC, Chrome and others) and suggests the right arguments. You confirm before applying.
- **Queue and progress** — processes items one at a time, with progress, stop-after-current-item and live logging.
- **Portable shortcuts** — creates desktop and Start menu shortcuts for extracted programs.
- **Portable catalog with automatic backups** — manual backup and JSON import with merge or replace, plus an optional custom icon per item. Before removing, importing, changing the root or restoring, the app keeps up to 20 rotating automatic backups.
- **Context-aware More options menu** — groups Catalog, Selected item (with the program name) and Help; actions that do not apply are disabled when nothing is selected or while the queue is running, and Remove is highlighted as a danger action.
- **Card context menu** — right-click to configure, open the item folder, show the source file location, copy the source path, create shortcuts, move up/down and remove.
- **Keyboard shortcuts, Help and About** — `F1` lists the shortcuts; the About dialog shows version, license, repository, issues, third-party licenses and copyable diagnostics without passwords or personal paths.
- **Undo removal and status-bar feedback** — `Ctrl+Z` or the Undo button puts the item back in its original position; each action confirms the result in the status bar and can offer shortcuts such as Open folder.
- **Complete tutorial and guided tour** — on first launch, a welcome box presents every app feature and asks whether you want a guided tutorial through the tool, with 7 steps that highlight the controls. Reopen it from More options → Help → Installation Center tutorial; available in Portuguese and English.
- **Two fixed themes and a bilingual interface** — Light and Dark sharing one visual identity, in English and Portuguese.
- **No surprises when adding** — nothing runs just by adding a file. Starting the queue always asks for confirmation.

## What's new in version 1.2.0

### Complete tutorial on first launch

The first time Installation Center opens, a welcome box presents a complete guide to what the app does and everything you can do with it: catalog, adding and configuring programs, action types, install queue, installer profiles, shortcuts, menus, backups, restore, undo, root folder, logs, themes, languages and safety.

At the bottom, the app asks: **“Would you like a guided tutorial through the tool now?”**, with **Not now** and **Take the guided tutorial**. The choice is saved in `%LOCALAPPDATA%\CentralInstalacaoVisual\tutorial.json`, so this first-run box does not appear again on later launches.

![Complete tutorial box on first launch](docs/preview-tutorial-en.png)

### Guided tutorial through the tool

Choosing **Take the guided tutorial** opens a guided tutorial card that walks you through 7 steps — catalog, adding files, selecting and configuring, installing or extracting, More options, backups/undo/status and themes/language/help. Each step highlights the matching control in the window and can be navigated with **Back**, **Next**, **Finish** or **Exit tutorial**, as well as the `←`/`→` arrows and `Esc`.

![Guided tutorial highlighting the More options menu](docs/preview-tour-en.png)

### Tutorial always available in More options

The complete tutorial can also be opened at any time from **More options → Help → Installation Center tutorial…** or with the **Open full tutorial** button in the Help window (`F1`). All content, buttons, the guided tour and status messages exist in **English** and **Portuguese (Brazil)**, follow the active Light/Dark theme and share the same visual identity as the other dialogs. While the queue is running, the tutorial can still be read, but the guided tour button is disabled.

## What's new in version 1.1.0

### Context-aware More options

The **More options** button now opens three groups:

- **Catalog** — back up the catalog, import a backup, restore the latest automatic backup, change the root folder and open the app data and logs folders.
- **Selected item — program name** — configure the program, open the item folder, create shortcuts and remove the item. With nothing selected, the group is disabled with the hint “Select a program in the catalog”. While the queue is running, only safe actions remain available, such as opening folders and Help.
- **Help** — keyboard shortcuts and About Installation Center and licenses.

### Card context menu

**Right-click** a card to open: Configure program…, Open item folder, Show source file location, Copy source path, Create item shortcuts…, Move up, Move down and Remove from catalog…. Move entries are disabled at the list boundaries, Create shortcuts is disabled when the item has no shortcuts configured, and Remove is shown in red. Double-clicking a card still opens its configuration.

### Keyboard shortcuts

| Shortcut | Action |
| --- | --- |
| `Ctrl+B` | Back up the catalog |
| `Ctrl+I` | Import catalog backup |
| `Ctrl+L` | Open logs folder |
| `Ctrl+E` | Configure selected item |
| `Delete` | Remove selected item (with confirmation) |
| `Ctrl+Z` | Undo the last removal |
| `Alt+M` | Open the More options menu |
| `F1` | Open the shortcuts window |

Shortcuts are ignored while focus is in a text field or in a dialog.

### Automatic backups, restore and undo

Before removing, importing, changing the root folder or restoring a backup, the app automatically saves the catalog under `%LOCALAPPDATA%\CentralInstalacaoVisual\backups`. The folder keeps at most **20 automatic backups**; the oldest ones are discarded. Use **More options → Catalog → Restore latest automatic backup…** to return to the most recent backup. The current catalog is copied before being replaced, and the backup date is shown in the confirmation.

After removing an item, use **Undo** in the status bar or `Ctrl+Z` to put it back in its original position. Undo applies to the last removal and is cleared by another structural action (moving, importing, changing the root or restoring). Removing from the catalog does not delete the source installer or the extracted folder.

## Themes

The visual refresh uses an original identity in two fixed modes. The color picker is gone: you only choose **Light** or **Dark**, and the preference is remembered between sessions. On first launch the app follows the Windows light or dark mode.

| Theme | Background | Surface | Text | Accent |
| --- | --- | --- | --- | --- |
| **Light** | `#F2F6F5` | `#FFFFFF` | `#102A2E` | `#0B6B66` |
| **Dark** | `#0B181B` | `#13292E` | `#ECF7F4` | `#5ED3C7` |

Text color pairs are checked for **WCAG AA** contrast (at least 4.5:1) in [`tests/test_interface_central.py`](tests/test_interface_central.py). Cards, pill buttons, rounded icon tiles, checkboxes and the theme/language selectors are drawn directly in Tkinter, with no extra UI libraries. The native Windows title bar follows the active theme too.

## Usage

1. Download `CentralInstalacao.exe` from the [Releases](https://github.com/Miguel156/Automate-Installation-Center/releases/latest) page or the `CentralInstalacao-1.2.0-onefile.zip` bundle.
2. Run `CentralInstalacao.exe`. Python, Pillow and 7-Zip are not required. On first launch, it shows the complete tutorial and asks whether you want the guided tutorial through the tool.
3. Click **＋ Add** and choose installers (`.exe`, `.msi`) or compressed files.
4. Adjust each item as needed: arguments, extraction folder, password, shortcuts and icon.
5. Select the programs you want and click **Install Selected**. Confirm the run.
6. Follow the queue, log and result of each item. To stop safely, use **Stop after current item**.

> Tip: right-click a card for the item menu, use **More options** for catalog actions, and press `F1` to see the shortcuts. The status bar confirms each action and can offer **Open folder** or **Undo**.

Your data lives in `%LOCALAPPDATA%\CentralInstalacaoVisual` — catalog, preferences, theme, language, icons, logs, automatic backups and the tutorial preference. The application does not upload this data to the internet.

## Requirements

- **To use the executable:** Windows 10 or 11 x64. Python, Pillow and 7-Zip are already bundled. Some installers may request administrator permission (UAC), internet access or a reboot.
- **To run from source:** Python 3.10 or newer with Tkinter and Pillow 10 or newer (`pip install -r requirements.txt`). The project's 7-Zip x64 engine lives in `vendor/7zip`.
- **To build the executable:** x64 Python, the packages in `requirements-build.txt` (Pillow and PyInstaller) and an official 7-Zip x64 installation — found in `Program Files` or passed with `--sevenzip`.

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

Build the executable and distribution package:

```powershell
pip install -r requirements-build.txt
python compilar.py --mode onefile
```

The executable is written to `dist\onefile\CentralInstalacao.exe` and the bundle `CentralInstalacao-1.2.0-onefile.zip` is created at the project root. The build also produces `dist\onefile\Licencas`, `THIRD_PARTY_NOTICES.txt` and `build_manifest.json`. For a diagnostic console build, run `python compilar.py --mode onedir --console`.

The version shown in the window title, header badge and build manifest comes from `VERSION` in [`central_instalacao_visual.py`](central_instalacao_visual.py). The generated executable accepts `CentralInstalacao.exe --self-test` to validate profiles, the 7-Zip engine and password-protected extraction.

### Project layout

| Path | Responsibility |
| --- | --- |
| [`central_instalacao_visual.py`](central_instalacao_visual.py) | Main window, catalog, queue, installation, translations and dialogs |
| [`tutorial_central.py`](tutorial_central.py) | Complete tutorial and guided-tour content in Portuguese (Brazil) and English |
| [`interface_central.py`](interface_central.py) | Fixed palettes, contrast, fonts and Canvas-drawn components |
| [`perfis_instalacao.py`](perfis_instalacao.py) | Installer recognition and profile configuration editor |
| [`runtime_recursos.py`](runtime_recursos.py) | Bundled 7-Zip engine, subprocesses, licenses and self-test |
| [`compilar.py`](compilar.py) | Windows build with PyInstaller |
| [`assets/`](assets) | Brand icon in ICO and PNG |
| [`docs/`](docs) | Real UI screenshots used on this page |
| [`tests/`](tests) | Contract, contrast and translation tests |
| [`vendor/7zip/`](vendor/7zip) | 7-Zip x64 engine and DLL |
| [`third_party_licenses/`](third_party_licenses) | Third-party license texts |

## Security and limitations

- Archive passwords are stored in **plain text** in the local catalog. Do not use critical passwords.
- Automatic backups keep a local copy of the catalog, including any plain-text passwords; protect the user folder. When reporting a problem, use **About → Copy diagnostics**: the text includes no passwords or personal paths.
- The app runs installers you select. It **is not an antivirus** and does not verify file safety. Only use files from trusted sources.
- A recognized profile does not guarantee that a future installer version accepts the same arguments. Check the log and each result.
- Review items imported from a backup: the saved paths may not exist on this computer.
- The interface targets display scaling up to 250%. Above that, content scaling is capped so controls remain reachable.
- Third-party notices ship with the project in [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt) and under [`third_party_licenses/`](third_party_licenses).

## Contributing

Suggestions and fixes are welcome. Open an [Issue](https://github.com/Miguel156/Automate-Installation-Center/issues) or send a Pull Request describing the problem and how to test the change. Before submitting, run `python -m unittest discover -s tests -v`.

## License

Released under the [MIT](LICENSE) license. © 2026 Miguel156.

*This project was developed with the assistance of artificial intelligence.*
