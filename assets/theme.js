// theme.js — explicit light/dark override on top of the OS preference.
// Shared by the home site, the blog, the WS 26/27 hub, and (via
// site-nav.js) every course page. Stores the choice in localStorage under
// "theme". Each page's inline head script already resolves and sets
// data-theme on <html> before this runs (defaulting to the OS preference
// when nothing is stored), so that attribute is the single source of
// truth here — read it back instead of recomputing it, so this never
// disagrees with what's actually painted on screen.
(function () {
    function effectiveTheme() {
        return document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light";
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
