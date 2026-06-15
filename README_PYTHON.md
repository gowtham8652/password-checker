# PDR Password Strength Checker - Python Version

A desktop GUI application for checking password strength in real-time using Python and Tkinter.

## Features

✅ **Real-time evaluation** - Instant feedback as you type  
✅ **Visual feedback** - Color-coded strength meter and labels  
✅ **Clear requirements** - Checklist shows what's missing  
✅ **Privacy-focused** - All checking happens locally  
✅ **Password visibility toggle** - Show/hide password option  
✅ **Native desktop app** - No browser required  

## Requirements

- Python 3.6 or higher
- Tkinter (included with Python by default)

## Installation

No installation required! Just make sure you have Python installed:

```bash
# Check Python version
python --version
```

## Usage

### Run the application:

```bash
python password_checker.py
```

Or double-click the `password_checker.py` file if Python is configured for `.py` files.

## How It Works

The checker evaluates passwords based on five criteria:

1. **Length** - At least 8 characters
2. **Uppercase** - Contains uppercase letters (A-Z)
3. **Lowercase** - Contains lowercase letters (a-z)
4. **Numbers** - Contains numbers (0-9)
5. **Special characters** - Contains special characters (!@#$%^&*)

### Strength Levels

- **Very Weak** (1/5) - Only one criterion met
- **Weak** (2/5) - Two criteria met
- **Medium** (3/5) - Three criteria met
- **Strong** (4/5) - Four criteria met
- **Very Strong** (5/5) - All criteria met

## Creating a Standalone Executable

You can create a standalone `.exe` file that doesn't require Python:

```bash
# Install PyInstaller
pip install pyinstaller

# Create executable
pyinstaller --onefile --windowed --name "Password Checker" password_checker.py
```

The executable will be in the `dist` folder.

## Files

- `password_checker.py` - Main Python application
- `requirements.txt` - Dependencies (none required for basic usage)
- `README_PYTHON.md` - This file

## Platform Support

- ✅ Windows (tested)
- ✅ macOS (Tkinter included)
- ✅ Linux (may need to install python3-tk)

### Linux Setup

If Tkinter is not installed on Linux:

```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora
sudo dnf install python3-tkinter

# Arch Linux
sudo pacman -S tk
```

## Privacy

🔒 **Your password never leaves your device.** All evaluation happens locally in Python. No data is sent to any server or stored anywhere.

## Customization

You can easily customize the checker by editing `password_checker.py`:

- Change colors in the `self.colors` dictionary
- Modify password requirements in the `on_password_change()` method
- Adjust window size in `self.root.geometry()`
- Add new features like password generation or export

## Future Enhancements

Potential improvements:

- Common password blacklist checking
- Password entropy calculation
- Password generator with copy-to-clipboard
- Save/load password policies
- Dark mode toggle
- Multi-language support

## Troubleshooting

**Issue**: `ModuleNotFoundError: No module named 'tkinter'`  
**Solution**: Tkinter is not installed. Reinstall Python with Tkinter support or install it separately (see Linux Setup above).

**Issue**: Window appears blurry on high-DPI displays  
**Solution**: Add this to the beginning of `main()`:
```python
from ctypes import windll
windll.shcore.SetProcessDpiAwareness(1)
```

## License

Free to use and modify for personal or commercial projects.

## Credits

Built according to the PDR Password Strength Checker Product Requirements Document (Version 1.0).
