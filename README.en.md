# Installation Center

[![Latest release](https://img.shields.io/github/v/release/Miguel156/Automate-Installation-Center?display_name=tag&style=flat-square)](https://github.com/Miguel156/Automate-Installation-Center/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-0B6B66?style=flat-square)](LICENSE)
[![Windows 10 and 11](https://img.shields.io/badge/Windows-10%20%7C%2011-0B6B66?style=flat-square&logo=windows&logoColor=white)](#requirements)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-0B6B66?style=flat-square&logo=python&logoColor=white)](#development)
[![Tests](https://github.com/Miguel156/Automate-Installation-Center/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Miguel156/Automate-Installation-Center/actions/workflows/tests.yml)

**Install, extract and organize your Windows programs in one place — now with fixed Light and Dark themes built to last.**

[Português (Brasil)](README.md) | **English**

![Installation Center in dark theme with English interface](docs/preview-en.png)

## At a glance

| | |
| --- | --- |
| **Version** | 1.0.0 |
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
- **Portable catalog** — JSON backup and import, with merge or replace; optional custom icon per item.
- **Two fixed themes and a bilingual interface** — Light and Dark sharing one visual identity, in English and Portuguese.
- **No surprises when adding** — nothing runs just by adding a file. Starting the queue always asks for confirmation.

## Themes

The visual refresh uses an original identity in two fixed modes. The color picker is gone: you only choose **Light** or **Dark**, and the preference is remembered between sessions. On first launch the app follows the Windows light or dark mode.

| Theme | Background | Surface | Text | Accent |
| --- | --- | --- | --- | --- |
| **Light** | `#F2F6F5` | `#FFFFFF` | `#102A2E` | `#0B6B66` |
| **Dark** | `#0B181B` | `#13292E` | `#ECF7F4` | `#5ED3C7` |

Text color pairs are checked for **WCAG AA** contrast (at least 4.5:1) in [`tests/test_interface_central.py`](tests/test_interface_central.py). Cards, pill buttons, rounded icon tiles, checkboxes and the theme/language selectors are drawn directly in Tkinter, with no extra UI libraries. The native Windows title bar follows the active theme too.

## Usage

1. Download `CentralInstalacao.exe` from the [Releases](https://github.com/Miguel156/Automate-Installation-Center/releases/latest) page or the `CentralInstalacao-1.0.0-onefile.zip` bundle.
2. Run `CentralInstalacao.exe`. Python, Pillow and 7-Zip are not required.
3. Click **＋ Add** and choose installers (`.exe`, `.msi`) or compressed files.
4. Adjust each item as needed: arguments, extraction folder, password, shortcuts and icon.
5. Select the programs you want and click **Install Selected**. Confirm the run.
6. Follow the queue, log and result of each item. To stop safely, use **Stop after current item**.

Your data lives in `%LOCALAPPDATA%\CentralInstalacaoVisual` — catalog, preferences, theme, language, icons and logs. The application does not upload this data to the internet.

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

The executable is written to `dist\onefile\CentralInstalacao.exe` and the bundle `CentralInstalacao-1.0.0-onefile.zip` is created at the project root. The build also produces `dist\onefile\Licencas`, `THIRD_PARTY_NOTICES.txt` and `build_manifest.json`. For a diagnostic console build, run `python compilar.py --mode onedir --console`.

The version shown in the window title, header badge and build manifest comes from `VERSION` in [`central_instalacao_visual.py`](central_instalacao_visual.py). The generated executable accepts `CentralInstalacao.exe --self-test` to validate profiles, the 7-Zip engine and password-protected extraction.

### Project layout

| Path | Responsibility |
| --- | --- |
| [`central_instalacao_visual.py`](central_instalacao_visual.py) | Main window, catalog, queue, installation, translations and dialogs |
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
