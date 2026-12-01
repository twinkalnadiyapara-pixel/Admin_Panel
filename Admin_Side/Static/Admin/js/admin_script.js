document.addEventListener("DOMContentLoaded", function () {

    // Sidebar Toggle
    const toggleButton = document.getElementById("toggleSidebar");
    const sidebar = document.getElementById("sidebar");
    const mainContent = document.querySelector(".main-content");

    if (toggleButton && sidebar && mainContent) {

        toggleButton.addEventListener("click", function () {

            if (window.innerWidth <= 768) {

                sidebar.classList.toggle("mobile-open");

            } else {

                sidebar.classList.toggle("collapsed");
                mainContent.classList.toggle("expanded");

            }

        });

    }


    // Common Dropdown Toggle
    document.querySelectorAll(".dropdown-toggle").forEach(function (button) {

        button.addEventListener("click", function () {

            const menu = this.closest(".menu-dropdown");

            if (menu) {
                menu.classList.toggle("open");
            }

        });

    });

});