"""
PDR Password Strength Checker - Python GUI Version
A desktop application for checking password strength in real-time
"""

import tkinter as tk
from tkinter import ttk
import re


class PasswordStrengthChecker:
    """Main application class for password strength checking"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("PDR Password Strength Checker")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        # Color scheme
        self.colors = {
            'bg': '#f8fafc',
            'card': '#ffffff',
            'text': '#1e293b',
            'text_light': '#64748b',
            'border': '#e2e8f0',
            'focus': '#3b82f6',
            'very_weak': '#dc2626',
            'weak': '#ea580c',
            'medium': '#f59e0b',
            'strong': '#84cc16',
            'very_strong': '#22c55e'
        }
        
        self.strength_levels = {
            0: {'label': 'Enter a password to begin', 'color': self.colors['text_light']},
            1: {'label': 'Very Weak', 'color': self.colors['very_weak']},
            2: {'label': 'Weak', 'color': self.colors['weak']},
            3: {'label': 'Medium', 'color': self.colors['medium']},
            4: {'label': 'Strong', 'color': self.colors['strong']},
            5: {'label': 'Very Strong', 'color': self.colors['very_strong']}
        }
        
        self.password_visible = False
        
        self.setup_ui()
        
    def setup_ui(self):
        """Create the user interface"""
        self.root.configure(bg=self.colors['bg'])
        
        # Main container
        main_frame = tk.Frame(self.root, bg=self.colors['card'], padx=30, pady=30)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        header_frame = tk.Frame(main_frame, bg=self.colors['card'])
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title = tk.Label(
            header_frame,
            text="Password Strength Checker",
            font=("Segoe UI", 20, "bold"),
            bg=self.colors['card'],
            fg=self.colors['text']
        )
        title.pack()
        
        subtitle = tk.Label(
            header_frame,
            text="Create a strong password with real-time feedback",
            font=("Segoe UI", 10),
            bg=self.colors['card'],
            fg=self.colors['text_light']
        )
        subtitle.pack()
        
        # Password input section
        input_frame = tk.Frame(main_frame, bg=self.colors['card'])
        input_frame.pack(fill=tk.X, pady=(0, 20))
        
        input_label = tk.Label(
            input_frame,
            text="Enter your password",
            font=("Segoe UI", 10, "bold"),
            bg=self.colors['card'],
            fg=self.colors['text'],
            anchor='w'
        )
        input_label.pack(fill=tk.X, pady=(0, 5))
        
        # Password entry with toggle button
        entry_container = tk.Frame(input_frame, bg=self.colors['card'])
        entry_container.pack(fill=tk.X)
        
        self.password_var = tk.StringVar()
        self.password_var.trace('w', lambda *args: self.on_password_change())
        
        self.password_entry = tk.Entry(
            entry_container,
            textvariable=self.password_var,
            font=("Segoe UI", 12),
            bg='white',
            fg=self.colors['text'],
            relief=tk.SOLID,
            borderwidth=2,
            show='•'
        )
        self.password_entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, ipady=8, padx=(0, 5))
        self.password_entry.bind('<Return>', self.on_enter_pressed)
        self.password_entry.focus_set()  # Auto-focus on the password field
        
        self.toggle_btn = tk.Button(
            entry_container,
            text="👁",
            font=("Segoe UI", 12),
            bg='white',
            fg=self.colors['text_light'],
            relief=tk.SOLID,
            borderwidth=2,
            padx=10,
            command=self.toggle_password_visibility,
            cursor="hand2"
        )
        self.toggle_btn.pack(side=tk.RIGHT)
        
        # Strength indicator section
        strength_frame = tk.Frame(main_frame, bg=self.colors['card'])
        strength_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.strength_label = tk.Label(
            strength_frame,
            text="Enter a password to begin",
            font=("Segoe UI", 10, "bold"),
            bg=self.colors['card'],
            fg=self.colors['text_light'],
            anchor='w'
        )
        self.strength_label.pack(fill=tk.X, pady=(0, 5))
        
        # Strength meter
        meter_container = tk.Frame(strength_frame, bg=self.colors['border'], height=10)
        meter_container.pack(fill=tk.X)
        meter_container.pack_propagate(False)
        
        self.strength_meter = tk.Frame(meter_container, bg=self.colors['text_light'], width=0)
        self.strength_meter.pack(side=tk.LEFT, fill=tk.Y)
        
        # Feedback section
        feedback_frame = tk.Frame(main_frame, bg=self.colors['card'])
        feedback_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        feedback_title = tk.Label(
            feedback_frame,
            text="Password Requirements",
            font=("Segoe UI", 12, "bold"),
            bg=self.colors['card'],
            fg=self.colors['text'],
            anchor='w'
        )
        feedback_title.pack(fill=tk.X, pady=(0, 10))
        
        # Requirements checklist
        self.requirements = {
            'length': {'text': 'At least 8 characters', 'met': False},
            'uppercase': {'text': 'Contains uppercase letter (A-Z)', 'met': False},
            'lowercase': {'text': 'Contains lowercase letter (a-z)', 'met': False},
            'number': {'text': 'Contains number (0-9)', 'met': False},
            'special': {'text': 'Contains special character (!@#$%^&*)', 'met': False}
        }
        
        self.requirement_labels = {}
        
        for key, req in self.requirements.items():
            req_frame = tk.Frame(feedback_frame, bg=self.colors['card'])
            req_frame.pack(fill=tk.X, pady=3)
            
            icon_label = tk.Label(
                req_frame,
                text="○",
                font=("Segoe UI", 12),
                bg=self.colors['card'],
                fg=self.colors['text_light'],
                width=2
            )
            icon_label.pack(side=tk.LEFT)
            
            text_label = tk.Label(
                req_frame,
                text=req['text'],
                font=("Segoe UI", 10),
                bg=self.colors['card'],
                fg=self.colors['text_light'],
                anchor='w'
            )
            text_label.pack(side=tk.LEFT, fill=tk.X)
            
            self.requirement_labels[key] = {'icon': icon_label, 'text': text_label}
        
        # Privacy notice
        privacy_frame = tk.Frame(main_frame, bg='#f0fdf4', relief=tk.SOLID, borderwidth=1)
        privacy_frame.pack(fill=tk.X)
        
        privacy_label = tk.Label(
            privacy_frame,
            text="🔒 Your password is checked locally and never sent to any server",
            font=("Segoe UI", 9),
            bg='#f0fdf4',
            fg='#166534',
            pady=10,
            padx=10
        )
        privacy_label.pack()
        
        # Hint label
        hint_label = tk.Label(
            main_frame,
            text="💡 Press Enter to copy password to clipboard",
            font=("Segoe UI", 9, "italic"),
            bg=self.colors['card'],
            fg=self.colors['text_light'],
            pady=5
        )
        hint_label.pack()
        
    def on_password_change(self):
        """Handle password input changes and update UI"""
        password = self.password_var.get()
        
        if len(password) == 0:
            self.update_ui(0, {})
            return
        
        # Evaluate password criteria
        criteria = {
            'length': len(password) >= 8,
            'uppercase': bool(re.search(r'[A-Z]', password)),
            'lowercase': bool(re.search(r'[a-z]', password)),
            'number': bool(re.search(r'[0-9]', password)),
            'special': bool(re.search(r'[!@#$%^&*()_+\-=\[\]{};\':"\\|,.<>\/?]', password))
        }
        
        # Calculate score
        score = sum(criteria.values())
        
        self.update_ui(score, criteria)
    
    def update_ui(self, score, criteria):
        """Update all UI elements based on password score"""
        strength = self.strength_levels[score]
        
        # Update strength label
        self.strength_label.config(
            text=strength['label'],
            fg=strength['color']
        )
        
        # Update strength meter
        meter_width = (score / 5) * 100  # Percentage
        self.strength_meter.config(
            bg=strength['color'],
            width=int(meter_width * 4)  # Adjust multiplier based on container width
        )
        
        # Update requirement checklist
        for key, labels in self.requirement_labels.items():
            if criteria.get(key, False):
                labels['icon'].config(text="✓", fg=self.colors['very_strong'])
                labels['text'].config(fg=self.colors['very_strong'])
            else:
                labels['icon'].config(text="○", fg=self.colors['text_light'])
                labels['text'].config(fg=self.colors['text_light'])
    
    def toggle_password_visibility(self):
        """Toggle between showing and hiding password"""
        self.password_visible = not self.password_visible
        
        if self.password_visible:
            self.password_entry.config(show='')
            self.toggle_btn.config(text="👁‍🗨")
        else:
            self.password_entry.config(show='•')
            self.toggle_btn.config(text="👁")
    
    def on_enter_pressed(self, event):
        """Handle Enter key press - copy password or show confirmation"""
        password = self.password_var.get()
        
        if len(password) == 0:
            return
        
        # Calculate score to check strength
        criteria = {
            'length': len(password) >= 8,
            'uppercase': bool(re.search(r'[A-Z]', password)),
            'lowercase': bool(re.search(r'[a-z]', password)),
            'number': bool(re.search(r'[0-9]', password)),
            'special': bool(re.search(r'[!@#$%^&*()_+\-=\[\]{};\':"\\|,.<>\/?]', password))
        }
        score = sum(criteria.values())
        
        # Copy to clipboard
        self.root.clipboard_clear()
        self.root.clipboard_append(password)
        self.root.update()
        
        # Show confirmation message
        strength_level = self.strength_levels[score]['label']
        self.show_message(f"Password copied to clipboard!\nStrength: {strength_level}", score)
    
    def show_message(self, message, score):
        """Show a temporary message popup"""
        popup = tk.Toplevel(self.root)
        popup.title("Password Copied")
        popup.geometry("300x150")
        popup.resizable(False, False)
        popup.configure(bg=self.colors['card'])
        
        # Center the popup
        popup.transient(self.root)
        popup.grab_set()
        
        # Message with appropriate color
        color = self.strength_levels[score]['color']
        
        msg_label = tk.Label(
            popup,
            text=message,
            font=("Segoe UI", 11),
            bg=self.colors['card'],
            fg=color,
            justify=tk.CENTER,
            pady=20
        )
        msg_label.pack(expand=True)
        
        ok_button = tk.Button(
            popup,
            text="OK",
            font=("Segoe UI", 10, "bold"),
            bg=color,
            fg='white',
            relief=tk.FLAT,
            padx=30,
            pady=8,
            cursor="hand2",
            command=popup.destroy
        )
        ok_button.pack(pady=(0, 20))
        
        # Auto-close after 2 seconds
        popup.after(2000, popup.destroy)
        
        # Center popup on screen
        popup.update_idletasks()
        x = (popup.winfo_screenwidth() // 2) - (popup.winfo_width() // 2)
        y = (popup.winfo_screenheight() // 2) - (popup.winfo_height() // 2)
        popup.geometry(f"+{x}+{y}")


def main():
    """Main entry point for the application"""
    root = tk.Tk()
    app = PasswordStrengthChecker(root)
    root.mainloop()


if __name__ == "__main__":
    main()
