// Authentication Page Functionality
document.addEventListener('DOMContentLoaded', function() {
    const userTypeBtns = document.querySelectorAll('.user-type-btn');
    const signInForm = document.getElementById('signinFormElement');
    const signUpForm = document.getElementById('signupFormElement');
    const signInFormCard = document.getElementById('signInForm');
    const signUpFormCard = document.getElementById('signUpForm');
    const switchToSignupLink = document.getElementById('switchToSignup');
    const switchToSigninLink = document.getElementById('switchToSignin');
    const togglePasswordBtns = document.querySelectorAll('.toggle-password');
    
    let currentUserType = 'user';

    // User Type Selection
    userTypeBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            userTypeBtns.forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            currentUserType = this.dataset.type;
            clearAllMessages();
            clearForms();
            switchToSignin(); // Reset to signin form
        });
    });

    // Form switching
    switchToSignupLink.addEventListener('click', function(e) {
        e.preventDefault();
        switchToSignup();
    });

    switchToSigninLink.addEventListener('click', function(e) {
        e.preventDefault();
        switchToSignin();
    });

    function switchToSignup() {
        signInFormCard.classList.add('hidden');
        signUpFormCard.classList.remove('hidden');
        clearAllMessages();
    }

    function switchToSignin() {
        signUpFormCard.classList.add('hidden');
        signInFormCard.classList.remove('hidden');
        clearAllMessages();
    }

    // Toggle password visibility
    togglePasswordBtns.forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('data-target');
            const inputField = document.getElementById(targetId);
            const isPassword = inputField.type === 'password';
            inputField.type = isPassword ? 'text' : 'password';
            this.innerHTML = isPassword ? '<i class="fas fa-eye-slash"></i>' : '<i class="fas fa-eye"></i>';
        });
    });

    // Sign In Form Submission
    signInForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        clearAllMessages();

        const email = document.getElementById('signin-email').value.trim();
        const password = document.getElementById('signin-password').value.trim();

        // Validation
        if (!email || !password) {
            showError('signinEmailError', 'Please enter email and password');
            return;
        }

        if (!isValidEmail(email)) {
            showError('signinEmailError', 'Please enter a valid email address');
            return;
        }

        await submitSignIn(email, password);
    });

    // Sign Up Form Submission
    signUpForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        clearAllMessages();

        const fullname = document.getElementById('signup-fullname').value.trim();
        const email = document.getElementById('signup-email').value.trim();
        const password = document.getElementById('signup-password').value.trim();
        const confirmPassword = document.getElementById('signup-confirm-password').value.trim();

        // Validation
        if (!fullname) {
            showError('signupFullnameError', 'Please enter your full name');
            return;
        }

        if (!email) {
            showError('signupEmailError', 'Please enter an email address');
            return;
        }

        if (!isValidEmail(email)) {
            showError('signupEmailError', 'Please enter a valid email address');
            return;
        }

        if (!password || password.length < 6) {
            showError('signupPasswordError', 'Password must be at least 6 characters');
            return;
        }

        if (password !== confirmPassword) {
            showError('signupConfirmPasswordError', 'Passwords do not match');
            return;
        }

        await submitSignUp(fullname, email, password);
    });

    // Submit Sign In
    async function submitSignIn(email, password) {
        const submitBtn = signInForm.querySelector('.btn-login');
        const originalText = submitBtn.innerHTML;
        setButtonLoading(submitBtn, true);

        try {
            const response = await fetch('/api/signin', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    email: email,
                    password: password,
                    userType: currentUserType
                })
            });

            const data = await response.json();

            if (response.ok) {
                showFormMessage('signinMessage', 'success', `Welcome ${currentUserType === 'admin' ? 'Admin' : 'User'}! Redirecting...`);
                
                // Store login info
                localStorage.setItem('userType', currentUserType);
                localStorage.setItem('userName', data.name || '');
                localStorage.setItem('userEmail', email);
                localStorage.setItem('authToken', data.token || '');
                localStorage.setItem('userId', data.id || '');

                setTimeout(() => {
                    const redirectUrl = currentUserType === 'admin' ? '/admin' : '/home';
                    window.location.href = redirectUrl;
                }, 1500);
            } else {
                showFormMessage('signinMessage', 'error', data.message || 'Invalid email or password');
            }
        } catch (error) {
            console.error('Error during sign in:', error);
            showFormMessage('signinMessage', 'error', 'Connection error. Please try again.');
        } finally {
            setButtonLoading(submitBtn, false, originalText);
        }
    }

    // Submit Sign Up
    async function submitSignUp(fullname, email, password) {
        const submitBtn = signUpForm.querySelector('.btn-login');
        const originalText = submitBtn.innerHTML;
        setButtonLoading(submitBtn, true);

        try {
            const response = await fetch('/api/signup', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    fullname: fullname,
                    email: email,
                    password: password,
                    userType: currentUserType
                })
            });

            const data = await response.json();

            if (response.ok) {
                showFormMessage('signupMessage', 'success', 'Account created successfully! Redirecting to login...');
                
                setTimeout(() => {
                    clearForms();
                    switchToSignin();
                    document.getElementById('signin-email').value = email;
                    showFormMessage('signinMessage', 'success', 'Please log in with your new account');
                }, 1500);
            } else {
                showFormMessage('signupMessage', 'error', data.message || 'Failed to create account. Email may already exist.');
            }
        } catch (error) {
            console.error('Error during sign up:', error);
            showFormMessage('signupMessage', 'error', 'Connection error. Please try again.');
        } finally {
            setButtonLoading(submitBtn, false, originalText);
        }
    }

    // Helper functions
    function isValidEmail(email) {
        const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return re.test(email);
    }

    function showError(elementId, message) {
        const errorEl = document.getElementById(elementId);
        if (errorEl) {
            errorEl.textContent = message;
            errorEl.classList.add('show');
        }
    }

    function showFormMessage(elementId, type, message) {
        const messageEl = document.getElementById(elementId);
        if (messageEl) {
            messageEl.className = `form-message show ${type}`;
            messageEl.textContent = message;
        }
    }

    function clearAllMessages() {
        document.querySelectorAll('.error-message').forEach(el => {
            el.classList.remove('show');
            el.textContent = '';
        });
        document.querySelectorAll('.form-message').forEach(el => {
            el.classList.remove('show', 'success', 'error');
            el.textContent = '';
        });
    }

    function clearForms() {
        signInForm.reset();
        signUpForm.reset();
        
        // Reset password field types
        document.getElementById('signin-password').type = 'password';
        document.getElementById('signup-password').type = 'password';
        document.getElementById('signup-confirm-password').type = 'password';
        
        // Reset toggle buttons
        togglePasswordBtns.forEach(btn => {
            btn.innerHTML = '<i class="fas fa-eye"></i>';
        });
    }

    function setButtonLoading(btn, isLoading, originalText = null) {
        if (isLoading) {
            btn.disabled = true;
            btn.classList.add('loading');
            btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processing...';
        } else {
            btn.disabled = false;
            btn.classList.remove('loading');
            btn.innerHTML = originalText || btn.innerHTML;
        }
    }

    // Real-time validation
    document.getElementById('signin-email').addEventListener('blur', function() {
        if (this.value && !isValidEmail(this.value)) {
            showError('signinEmailError', 'Invalid email format');
        } else {
            document.getElementById('signinEmailError').classList.remove('show');
        }
    });

    document.getElementById('signup-email').addEventListener('blur', function() {
        if (this.value && !isValidEmail(this.value)) {
            showError('signupEmailError', 'Invalid email format');
        } else {
            document.getElementById('signupEmailError').classList.remove('show');
        }
    });

    document.getElementById('signup-password').addEventListener('input', function() {
        const confirmBtn = document.getElementById('signup-confirm-password');
        if (this.value && confirmBtn.value && this.value !== confirmBtn.value) {
            showError('signupConfirmPasswordError', 'Passwords do not match');
        } else if (this.value && confirmBtn.value === '') {
            document.getElementById('signupConfirmPasswordError').classList.remove('show');
        }
    });

    document.getElementById('signup-confirm-password').addEventListener('input', function() {
        const passwordField = document.getElementById('signup-password');
        if (this.value && passwordField.value && this.value !== passwordField.value) {
            showError('signupConfirmPasswordError', 'Passwords do not match');
        } else {
            document.getElementById('signupConfirmPasswordError').classList.remove('show');
        }
    });
});
