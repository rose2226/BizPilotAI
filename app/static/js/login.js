
document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("loginForm");
    const emailInput = document.getElementById("email");
    const passwordInput = document.getElementById("password");
    const formMessage = document.getElementById("formMessage");

    // Show / hide password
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

    // Clear feedback while typing
    [emailInput, passwordInput].forEach(input => {
        input.addEventListener("input", () => {
            formMessage.textContent = "";
        });
    });

    // Login form validation
    form.addEventListener("submit", event => {
        const email = emailInput.value.trim();
        const password = passwordInput.value;

        formMessage.textContent = "";

        if (!email || !password) {
            event.preventDefault();
            formMessage.textContent = "Please enter your email and password.";
            return;
        }

        formMessage.textContent = "Signing you in...";
    });
});
