<p align="center">
  <img src="assets/logo.png" alt="Remove ENG from SRT logo" width="220">
</p>

# Remove ENG from SRT

Remove ENG from SRT is a small Windows utility that removes the literal subtitle tag `{\rENG}` from `.srt` files. It is designed for drag-and-drop use: drop one or more subtitle files onto the portable executable and it creates cleaned copies next to the originals.

## What it does

- Reads `.srt` files with UTF-8 BOM support.
- Removes every exact `{\rENG}` tag.
- Leaves the original subtitle file untouched.
- Writes a new file beside the original with `_sin_rENG` added before the `.srt` extension.
- Supports processing multiple `.srt` files at once.

Example:

```text
Movie.srt -> Movie_sin_rENG.srt
```

## Download the portable Windows app

1. Open the latest release on this repository.
2. Download `Limpiar_SRT.exe`.
3. Keep the executable anywhere you like, such as your Desktop or Downloads folder.
4. Drag one or more `.srt` files onto `Limpiar_SRT.exe`.
5. Wait for the console window to report the cleaned files.
6. Press Enter to close the window.

No installation is required.

## Use from source

You need Python 3.10 or newer.

```powershell
python script.py "C:\path\to\subtitle.srt"
```

You can pass multiple subtitle files:

```powershell
python script.py "C:\path\to\one.srt" "C:\path\to\two.srt"
```

## Build the portable EXE

Install Python 3.10 or newer, then install the build dependency:

```powershell
python -m pip install -r requirements-dev.txt
```

Build with PyInstaller:

```powershell
pyinstaller --clean --noconfirm Limpiar_SRT.spec
```

The portable executable will be created at:

```text
dist\Limpiar_SRT.exe
```

## Project files

- `script.py`: application source code.
- `Limpiar_SRT.spec`: PyInstaller build configuration.
- `assets/logo.png`: README logo.
- `assets/logo.ico`: Windows executable icon.
- `assets/logo.svg`: editable vector version of the logo.
- `requirements-dev.txt`: dependencies needed only for building the executable.

## Privacy and safety

This app runs locally on your computer. It does not use an API key, does not connect to the internet, and does not upload subtitle files anywhere.

## License

MIT License. See `LICENSE` for details.
