document.addEventListener("DOMContentLoaded", function () {

    const productCards = document.querySelectorAll(".product-card");

    productCards.forEach(function (card) {

        card.addEventListener("click", function (event) {

            if (event.target.closest("a")) {
                return;
            }

            const url = card.getAttribute("data-url");

            if (url) {
                window.location.href = url;
            }

        });

    });

    const toggleButtons = document.querySelectorAll(".toggle-password");

    toggleButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            const input = button.parentElement.querySelector("input");
            const icon = button.querySelector("i");

            if (input.type === "password") {
                input.type = "text";
                icon.classList.remove("bi-eye");
                icon.classList.add("bi-eye-slash");
            } else {
                input.type = "password";
                icon.classList.remove("bi-eye-slash");
                icon.classList.add("bi-eye");
            }

        });

    });

});

