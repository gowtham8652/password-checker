// Password Strength Checker
// All evaluation happens client-side for privacy

class PasswordStrengthChecker {
    constructor() {
        this.passwordInput = document.getElementById('password-input');
        this.toggleBtn = document.getElementById('toggle-btn');
        this.strengthLabel = document.getElementById('strength-label');
        this.strengthMeter = document.getElementById('strength-meter');
        this.feedbackItems = document.querySelectorAll('.feedback-item');
        
        this.strengthLevels = {
            0: { label: 'Enter a password to begin', class: '' },
            1: { label: 'Very Weak', class: 'very-weak' },
            2: { label: 'Weak', class: 'weak' },
            3: { label: 'Medium', class: 'medium' },
            4: { label: 'Strong', class: 'strong' },
            5: { label: 'Very Strong', class: 'very-strong' }
        };

        this.init();
    }

    init() {
        // Listen for password input
        this.passwordInput.addEventListener('input', () => this.evaluatePassword());
        
        // Toggle password visibility
        this.toggleBtn.addEventListener('click', () => this.togglePasswordVisibility());
        
        // Initial state
        this.updateUI(0, {});
    }

    evaluatePassword() {
        const password = this.passwordInput.value;
        
        if (password.length === 0) {
            this.updateUI(0, {});
            return;
        }

        const criteria = {
            length: password.length >= 8,
            uppercase: /[A-Z]/.test(password),
            lowercase: /[a-z]/.test(password),
            number: /[0-9]/.test(password),
            special: /[!@#$%^&*()_+\-=\[\]{};':"\\|,.<>\/?]/.test(password)
        };

        // Calculate score based on PRD scoring logic
        let score = 0;
        if (criteria.length) score++;
        if (criteria.uppercase) score++;
        if (criteria.lowercase) score++;
        if (criteria.number) score++;
        if (criteria.special) score++;

        this.updateUI(score, criteria);
    }

    updateUI(score, criteria) {
        const strength = this.strengthLevels[score];
        
        // Update strength label
        this.strengthLabel.textContent = strength.label;
        this.strengthLabel.className = 'strength-label ' + strength.class;
        
        // Update strength meter
        this.strengthMeter.className = 'strength-meter ' + strength.class;
        this.strengthMeter.setAttribute('aria-valuenow', score);
        
        // Update feedback items
        this.feedbackItems.forEach(item => {
            const rule = item.getAttribute('data-rule');
            if (criteria[rule]) {
                item.classList.add('met');
                item.setAttribute('aria-label', `Requirement met: ${item.textContent}`);
            } else {
                item.classList.remove('met');
                item.setAttribute('aria-label', `Requirement not met: ${item.textContent}`);
            }
        });

        // Announce to screen readers
        if (score > 0) {
            const metCount = Object.values(criteria).filter(Boolean).length;
            const announcement = `${strength.label}. ${metCount} of 5 requirements met.`;
            this.announceToScreenReader(announcement);
        }
    }

    togglePasswordVisibility() {
        const isPassword = this.passwordInput.type === 'password';
        this.passwordInput.type = isPassword ? 'text' : 'password';
        this.toggleBtn.setAttribute('data-visible', isPassword);
        this.toggleBtn.setAttribute('aria-label', 
            isPassword ? 'Hide password' : 'Show password'
        );
    }

    announceToScreenReader(message) {
        // Create a live region announcement for screen readers
        const announcement = document.createElement('div');
        announcement.setAttribute('role', 'status');
        announcement.setAttribute('aria-live', 'polite');
        announcement.className = 'sr-only';
        announcement.textContent = message;
        
        document.body.appendChild(announcement);
        
        setTimeout(() => {
            document.body.removeChild(announcement);
        }, 1000);
    }
}

// Initialize the checker when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => {
        new PasswordStrengthChecker();
    });
} else {
    new PasswordStrengthChecker();
}
