// site-nav.js — one shared header/footer component for the WS 26/27 course
// sites, so each course doesn't carry its own copy of the same markup.
// Usage: <header class="site-header" data-site-header data-course="FOMO"></header>
//        <footer class="site-footer" data-site-footer></footer>
(function () {
    var COURSES = [
        { slug: "fomo", label: "FOMO" },
        { slug: "pmpp", label: "PMPP" },
        { slug: "hcsd", label: "HCSD" },
        { slug: "chinese", label: "Chinese I & II" },
    ];

    function courseLink(course, current) {
        var current_attr = course.label === current ? ' aria-current="page"' : "";
        return (
            '<a href="/ws26-27/' + course.slug + '/"' + current_attr + ">" + course.label + "</a>"
        );
    }

    document.querySelectorAll("[data-site-header]").forEach(function (mount) {
        var current = mount.dataset.course || "";
        mount.innerHTML =
            '<a class="site-name" href="/">Minh Nguyen</a>' +
            '<nav aria-label="Site">' +
            '<a href="/">Home</a>' +
            '<a href="/ws26-27/">WS 26/27</a>' +
            '<a href="/blog/">Blog</a>' +
            COURSES.map(function (course) {
                return courseLink(course, current);
            }).join("") +
            '<button type="button" class="theme-toggle" data-theme-toggle aria-label="Switch theme">&#9728;</button>' +
            "</nav>";
    });

    document.querySelectorAll("[data-site-footer]").forEach(function (mount) {
        mount.innerHTML =
            '<a href="/ws26-27/">&larr; All WS 26/27 courses</a> &middot; ' +
            '<a href="/">minhh.systems</a>';
    });
})();
