// Post table of contents: marks the section being read, and folds the list on small screens.
(() => {
    const toc = document.querySelector("details.toc");
    if (!toc) return;
    const links = [...toc.querySelectorAll('a[href^="#"]')];
    const heads = links.map((a) =>
        document.getElementById(decodeURIComponent(a.hash.slice(1))),
    );
    const current = toc.querySelector(".toc-current");
    const wide = matchMedia("(min-width: 1100px)");

    const fold = () => (toc.open = wide.matches);
    wide.addEventListener("change", fold);
    fold();
    toc.addEventListener("click", (e) => {
        if (e.target.closest("a") && !wide.matches) toc.open = false;
    });

    let active = -1;
    const mark = () => {
        const atEnd =
            innerHeight + scrollY >= document.documentElement.scrollHeight - 2;
        let i = heads.length - 1;
        if (!atEnd)
            while (i > 0 && heads[i].getBoundingClientRect().top > 120) i--;
        if (i === active) return;
        links[active]?.removeAttribute("aria-current");
        links[i].setAttribute("aria-current", "location");
        current.textContent = links[i].textContent;
        active = i;
        // Scroll only the sidebar itself, never the page.
        if (wide.matches)
            toc.scrollTop = links[i].offsetTop - toc.clientHeight / 2;
    };
    addEventListener("scroll", mark, { passive: true });
    addEventListener("resize", mark);
    mark();
})();
