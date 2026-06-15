# PDR Password Strength Checker

A lightweight, accessible web-based password strength checker that provides real-time feedback as users type.

## Features

✅ **Real-time evaluation** - Instant feedback as you type  
✅ **Visual feedback** - Color-coded strength meter and labels  
✅ **Clear requirements** - Checklist shows what's missing  
✅ **Privacy-focused** - All checking happens in the browser  
✅ **Accessible** - Keyboard navigation and screen reader support  
✅ **Responsive** - Works on desktop and mobile devices  
✅ **Password visibility toggle** - Show/hide password option  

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

## Usage

Simply open `index.html` in a web browser. No server or build process required.

```bash
# Open directly in your browser
open index.html

# Or use a simple HTTP server
python -m http.server 8000
# Then visit http://localhost:8000
```

## Files

- `index.html` - Main HTML structure
- `styles.css` - Styling and responsive design
- `script.js` - Password evaluation logic
- `README.md` - This file
- `PRD (1).md` - Product Requirements Document

## Browser Support

Works in all modern browsers:
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Accessibility

- ♿ Full keyboard navigation support
- 🔊 Screen reader compatible with ARIA labels
- 🎨 High contrast mode support
- ⚡ Respects reduced motion preferences

## Privacy

🔒 **Your password never leaves your device.** All evaluation happens client-side in JavaScript. No data is sent to any server.

## Future Enhancements

Potential improvements for future versions:

- Common password blacklist checking
- Password entropy calculation
- Configurable policy rules
- Dark mode support
- Multi-language support
- Password generator integration

## License

Free to use and modify for personal or commercial projects.

## Credits

Built according to the PDR Password Strength Checker Product Requirements Document (Version 1.0).
