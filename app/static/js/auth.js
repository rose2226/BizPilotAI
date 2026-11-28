
document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("registerForm");

    const nameInput = document.getElementById("full_name");
    const emailInput = document.getElementById("email");
    const passwordInput = document.getElementById("password");
    const confirmInput = document.getElementById("confirm_password");
    const termsInput = document.getElementById("terms");

    const strengthBar = document.getElementById("strengthBar");
    const strengthText = document.getElementById("strengthText");
    const formMessage = document.getElementById("formMessage");

    const setError = (input, errorId, message) => {
        const error = document.getElementById(errorId);
        const shell = input.closest(".input-shell");

        if (error) error.textContent = message;

        shell?.classList.toggle("has-error", Boolean(message));

        if (message) {
            shell?.classList.remove("is-valid");
        }
    };

    const setValid = (input) => {
        const shell = input.closest(".input-shell");

        shell?.classList.remove("has-error");
        shell?.classList.add("is-valid");
    };

    // Show and hide passwords
    document.querySelectorAll(".password-toggle").forEach(button => {
        button.addEventListener("click", () => {
            const input = document.getElementById(button.dataset.target);
            const showing = input.type === "text";

            input.type = showing ? "password" : "text";
            button.textContent = showing ? "Show" : "Hide";

            button.setAttribute(
                "aria-label",
                showing ? "Show password" : "Hide password"
            );
        });
    });

    // Password strength indicator
    passwordInput.addEventListener("input", () => {
        const password = passwordInput.value;
        let score = 0;

        if (password.length >= 8) score++;
        if (/[A-Z]/.test(password)) score++;
        if (/[0-9]/.test(password)) score++;
        if (/[^A-Za-z0-9]/.test(password)) score++;

        const levels = [
            { width: "0%", color: "transparent", text: "Use at least 8 characters." },
            { width: "25%", color: "#E17B78", text: "Weak password" },
            { width: "50%", color: "#D8B875", text: "Fair password" },
            { width: "75%", color: "#80B995", text: "Good password" },
            { width: "100%", color: "#20A783", text: "Strong password" }
        ];

        const level = levels[score];

        strengthBar.style.width = level.width;
        strengthBar.style.background = level.color;
        strengthText.textContent = level.text;

        if (password.length >= 8) {
            setError(passwordInput, "passwordError", "");
        }

        if (confirmInput.value) {
            validateConfirmation();
        }
    });

    // Full name validation
    function validateName() {
        const value = nameInput.value.trim();

        if (value.length < 2) {
            setError(nameInput, "nameError", "Please enter your full name.");
            return false;
        }

        setError(nameInput, "nameError", "");
        setValid(nameInput);
        return true;
    }

    // Email validation
    function validateEmail() {
        const value = emailInput.value.trim();
        const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        if (!emailPattern.test(value)) {
            setError(emailInput, "emailError", "Enter a valid email address.");
            return false;
        }

        setError(emailInput, "emailError", "");
        setValid(emailInput);
        return true;
    }

    // Password validation
    function validatePassword() {
        const value = passwordInput.value;

        if (value.length < 8) {
            setError(
                passwordInput,
                "passwordError",
                "Your password must contain at least 8 characters."
            );
            return false;
        }

        setError(passwordInput, "passwordError", "");
        setValid(passwordInput);
        return true;
    }

    // Confirm password validation
    function validateConfirmation() {
        if (!confirmInput.value || confirmInput.value !== passwordInput.value) {
            setError(
                confirmInput,
                "confirmError",
                "Your passwords do not match."
            );
            return false;
        }

        setError(confirmInput, "confirmError", "");
        setValid(confirmInput);
        return true;
    }

    // Live field validation
    nameInput.addEventListener("blur", validateName);
    emailInput.addEventListener("blur", validateEmail);
    passwordInput.addEventListener("blur", validatePassword);
    confirmInput.addEventListener("input", validateConfirmation);

    // Clear general message as user edits
    [nameInput, emailInput, passwordInput, confirmInput].forEach(input => {
        input.addEventListener("input", () => {
            formMessage.textContent = "";
        });
    });

    // Form submission
    form.addEventListener("submit", event => {
        formMessage.textContent = "";

        const nameValid = validateName();
        const emailValid = validateEmail();
        const passwordValid = validatePassword();
        const confirmationValid = validateConfirmation();

        const termsError = document.getElementById("termsError");

        if (!termsInput.checked) {
            termsError.textContent = "Please accept the terms to continue.";
        } else {
            termsError.textContent = "";
        }

        const isValid =
            nameValid &&
            emailValid &&
            passwordValid &&
            confirmationValid &&
            termsInput.checked;

        if (!isValid) {
            event.preventDefault();
            formMessage.textContent =
                "Please correct the highlighted fields.";
            return;
        }

        // Valid form: allow submission to the Flask backend.
        formMessage.textContent = "Creating your account...";
    });
});
