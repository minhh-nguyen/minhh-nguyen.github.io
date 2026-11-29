// theme.js — light/dark theme for every page.
// Works in either placement: blocking in <head> (resolves data-theme before
// first paint) or defer at the end of <body> (buttons already in the DOM).
(function () {
    var root = document.documentElement;

    function effective() {
        return root.getAttribute("data-theme") === "dark" ? "dark" : "light";
    }

    function paint(button) {
        var theme = effective();
        button.textContent = theme === "dark" ? "☾" : "☀";
        button.setAttribute("aria-label", theme === "dark" ? "Switch to light theme" : "Switch to dark theme");
        button.setAttribute("aria-pressed", theme === "dark");
    }

    // Pages that carry the inline resolver in <head> have already set the
    // attribute; setting it again to the same value is harmless.
    try {
        var t = localStorage.getItem("theme");
        if (t !== "light" && t !== "dark") {
            t = window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
        }
        root.setAttribute("data-theme", t);
    } catch (e) {}

    function init() {
        document.querySelectorAll("[data-theme-toggle]").forEach(function (button) {
            paint(button);
            button.addEventListener("click", function () {
                var next = effective() === "dark" ? "light" : "dark";
                root.setAttribute("data-theme", next);
                try {
                    localStorage.setItem("theme", next);
                } catch (e) {}
                paint(button);
            });
        });
    }

    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
    else init();
})();
