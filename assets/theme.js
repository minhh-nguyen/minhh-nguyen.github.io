// theme.js — explicit light/dark override on top of the OS preference.
// Shared by the home site, the blog, the WS 26/27 hub, and (via
// site-nav.js) every course page. Stores the choice in localStorage under
// "theme"; with nothing stored, the page follows prefers-color-scheme.
(function () {
    function effectiveTheme() {
        var stored = null;
        try {
            stored = localStorage.getItem("theme");
        } catch (e) {}
        if (stored === "light" || stored === "dark") return stored;
        return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    }

    function apply(button) {
        var theme = effectiveTheme();
        button.textContent = theme === "dark" ? "☾" : "☀";
        button.setAttribute("aria-label", theme === "dark" ? "Switch to light theme" : "Switch to dark theme");
        button.setAttribute("aria-pressed", theme === "dark");
    }

    document.querySelectorAll("[data-theme-toggle]").forEach(function (button) {
        apply(button);
        button.addEventListener("click", function () {
            var next = effectiveTheme() === "dark" ? "light" : "dark";
            document.documentElement.setAttribute("data-theme", next);
            try {
                localStorage.setItem("theme", next);
            } catch (e) {}
            apply(button);
        });
    });
})();
