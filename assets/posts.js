// Writing index: fills each post card from the post itself (h1, .meta date, .lede),
// so the list never goes stale. The text in the HTML is the fallback without JS.
(() => {
    const withWeekday = (text) => {
        const found = text.match(/\d{1,2} [A-Z][a-z]{2} \d{4}/);
        const day = found && new Date(`${found[0]} 00:00:00 UTC`);
        if (!day || Number.isNaN(day.getTime())) return text;
        const weekday = day.toLocaleDateString("en-GB", {
            weekday: "long",
            timeZone: "UTC",
        });
        return `${weekday}, ${text}`;
    };

    const fill = async (card) => {
        const response = await fetch(card.href, { cache: "no-cache" });
        if (!response.ok) return;
        const post = new DOMParser().parseFromString(
            await response.text(),
            "text/html",
        );
        const text = (selector) =>
            post
                .querySelector(`article ${selector}`)
                ?.textContent.trim()
                .replace(/\s+/g, " ");
        const put = (selector, value) => {
            if (value) card.querySelector(selector).textContent = value;
        };
        put(".post-title", text("h1"));
        put(".meta", withWeekday(text(".meta") ?? ""));
        put(".post-summary", text(".lede"));
    };

    // A failed request keeps the fallback text.
    for (const card of document.querySelectorAll("a.post-card"))
        fill(card).catch(() => {});
})();
