/* drills.js — retrieval-practice components shared by every lesson.
   Load AFTER course.js. No external libraries; works via file://.

   Components
   ----------
   1. Numeric drill   <div data-numeric data-answer="1156" data-tol="0"> … <input> <button data-check> <p class="feedback"> <div class="explain" hidden>
      Type a number, get instant feedback. data-tol is an absolute tolerance (default 0).

   2. Recall card     <div class="recall" data-recall="card-id"> <p class="q">…</p> <div class="model" hidden>…</div> </div>
      Write the answer from memory, reveal the model answer, grade yourself.
      The grade schedules the card for spaced review (see SCHEDULE below).

   3. Review deck     <div data-review-deck data-mode="due|all" data-tags="L0001,L0006"></div>
      Renders cards from window.REVIEW_DECK (assets/review-deck.js), interleaved
      and filtered to what is due today.

   4. Review stats    <div data-review-stats></div>
      Per-tag summary of how the learner graded themselves.

   Spacing: a Leitner-style schedule. "Missed" → back to box 0 (see it again this
   session and tomorrow). "Shaky" → stays low, due tomorrow. "Solid" → move up a box;
   the gap grows 1 → 3 → 7 → 16 → 35 days. */

(() => {
	"use strict";

	const KEY = "pmpp-review-v1";
	const DAY = 24 * 60 * 60 * 1000;
	const SCHEDULE = [0, 1, 3, 7, 16, 35]; /* days until next review, by box */

	function load()
	{
		try
		{
			return JSON.parse(localStorage.getItem(KEY) || "{}");
		}
		catch(e)
		{
			return {};
		}
	}

	function save(state)
	{
		try
		{
			localStorage.setItem(KEY, JSON.stringify(state));
		}
		catch(e)
		{
			/* private mode or blocked storage: grading still works for this visit */
		}
	}

	let state = load();

	function today()
	{
		const d = new Date();
		d.setHours(0, 0, 0, 0);
		return d.getTime();
	}

	function grade(id, tag, verdict)
	{
		const prev = state[id] || { box: 0, seen: 0, misses: 0 };
		let box = prev.box;
		if(verdict === "missed")
			box = 0;
		else if(verdict === "shaky")
			box = Math.min(box, 1);
		else
			box = Math.min(box + 1, SCHEDULE.length - 1);

		const gap = verdict === "solid" ? SCHEDULE[box] : 1;
		state[id] = {
			box,
			tag: tag || prev.tag || "",
			seen: prev.seen + 1,
			misses: prev.misses + (verdict === "missed" ? 1 : 0),
			last: verdict,
			due: today() + gap * DAY
		};
		save(state);
		refreshStats();
		return state[id];
	}

	function isDue(id)
	{
		const s = state[id];
		return !s || s.due <= today();
	}

	function describeNext(s)
	{
		const days = Math.round((s.due - today()) / DAY);
		return days <= 0 ? "due again today" : days === 1 ? "next review: tomorrow" : "next review: in " + days + " days";
	}

	/* ---------------- 1. Numeric drill ---------------- */
	for(const box of document.querySelectorAll("[data-numeric]"))
	{
		const input = box.querySelector("input");
		const button = box.querySelector("[data-check]");
		const feedback = box.querySelector(".feedback");
		const explain = box.querySelector(".explain");
		const answer = Number(box.dataset.answer);
		const tol = Number(box.dataset.tol || 0);
		if(!input || !button || !feedback)
			continue;

		const check = () => {
			const raw = input.value.trim().replace(/[,\s_]/g, "");
			if(raw === "" || Number.isNaN(Number(raw)))
			{
				feedback.textContent = "Enter a number first.";
				feedback.className = "feedback bad-text";
				return;
			}
			const ok = Math.abs(Number(raw) - answer) <= tol;
			feedback.textContent = ok ? "Correct." : "Not yet — redo the arithmetic step by step.";
			feedback.className = "feedback " + (ok ? "ok-text" : "bad-text");
			if(ok && explain)
				explain.hidden = false;
		};
		button.addEventListener("click", check);
		input.addEventListener("keydown", (e) => {
			if(e.key === "Enter")
				check();
		});
	}

	/* ---------------- 2. Recall card ---------------- */
	function wireRecall(card, onGraded)
	{
		const id = card.dataset.recall;
		const tag = card.dataset.tag || "";
		const model = card.querySelector(".model");
		if(!id || !model)
			return;

		const area = document.createElement("textarea");
		area.rows = 3;
		area.placeholder = "Answer from memory first — writing it down is the exercise.";
		area.setAttribute("aria-label", "Your answer");

		const reveal = document.createElement("button");
		reveal.type = "button";
		reveal.textContent = "Reveal model answer";

		const grades = document.createElement("div");
		grades.className = "grades";
		grades.hidden = true;
		grades.innerHTML = "<span>How did you do?</span>";
		const status = document.createElement("p");
		status.className = "feedback";

		for(const [verdict, label] of [["missed", "Missed it"], ["shaky", "Partly / shaky"], ["solid", "Solid"]])
		{
			const b = document.createElement("button");
			b.type = "button";
			b.textContent = label;
			b.className = "grade-" + verdict;
			b.addEventListener("click", () => {
				const s = grade(id, tag, verdict);
				status.textContent = "Saved — " + describeNext(s) + ".";
				status.className = "feedback " + (verdict === "solid" ? "ok-text" : "bad-text");
				for(const other of grades.querySelectorAll("button"))
					other.disabled = true;
				if(onGraded)
					onGraded(verdict);
			});
			grades.appendChild(b);
		}

		reveal.addEventListener("click", () => {
			model.hidden = false;
			grades.hidden = false;
			reveal.hidden = true;
		});

		model.before(area, reveal);
		model.after(grades, status);

		const s = state[id];
		if(s)
		{
			const hint = document.createElement("span");
			hint.className = "recall-meta";
			hint.textContent = "reviewed " + s.seen + "× · last: " + s.last;
			card.prepend(hint);
		}
	}

	for(const card of document.querySelectorAll("[data-recall]"))
		wireRecall(card);

	/* ---------------- 3. Review deck ---------------- */
	function shuffle(list)
	{
		for(let i = list.length - 1; i > 0; --i)
		{
			const j = Math.floor(Math.random() * (i + 1));
			[list[i], list[j]] = [list[j], list[i]];
		}
		return list;
	}

	function escapeText(s)
	{
		const d = document.createElement("div");
		d.textContent = s;
		return d.innerHTML;
	}

	for(const host of document.querySelectorAll("[data-review-deck]"))
	{
		const deck = Array.isArray(window.REVIEW_DECK) ? window.REVIEW_DECK : [];
		const tags = (host.dataset.tags || "").split(",").map((t) => t.trim()).filter(Boolean);
		let mode = host.dataset.mode || "due";

		const bar = document.createElement("div");
		bar.className = "deck-bar";
		const counter = document.createElement("span");
		const toggle = document.createElement("button");
		toggle.type = "button";
		const list = document.createElement("div");
		bar.append(counter, toggle);
		host.append(bar, list);

		const render = () => {
			const pool = deck.filter((c) => (tags.length === 0 || tags.includes(c.tag)) && (mode === "all" || isDue(c.id)));
			shuffle(pool);
			list.innerHTML = "";
			counter.textContent = mode === "all"
				? pool.length + " cards (all, shuffled)"
				: pool.length + " cards due today of " + deck.length;
			toggle.textContent = mode === "all" ? "Show only due cards" : "Practise all cards";

			if(pool.length === 0)
			{
				list.innerHTML = "<p class=\"deck-empty\">Nothing due today. Come back tomorrow — spacing is what makes it stick.</p>";
				return;
			}

			pool.forEach((c, n) => {
				const card = document.createElement("div");
				card.className = "recall" + (c.kind === "bug" ? " bug" : "");
				card.dataset.recall = c.id;
				card.dataset.tag = c.tag;
				const label = c.kind === "bug" ? "Find the bug" : c.kind === "predict" ? "Predict" : "Recall";
				let html = "<span class=\"recall-kind\">" + (n + 1) + " · " + label + " · " + escapeText(c.tag) + "</span>";
				html += "<p class=\"q\">" + c.q + "</p>";
				if(c.code)
					html += "<pre><code>" + escapeText(c.code) + "</code></pre>";
				html += "<div class=\"model\" hidden>" + c.a + (c.link ? " <a href=\"" + c.link + "\">Revisit →</a>" : "") + "</div>";
				card.innerHTML = html;
				list.appendChild(card);
				wireRecall(card);
			});
		};

		toggle.addEventListener("click", () => {
			mode = mode === "all" ? "due" : "all";
			render();
		});
		render();
	}

	/* ---------------- 4. Review stats ---------------- */
	function refreshStats()
	{
		for(const host of document.querySelectorAll("[data-review-stats]"))
		{
			const byTag = {};
			for(const s of Object.values(state))
			{
				const t = s.tag || "other";
				byTag[t] = byTag[t] || { cards: 0, solid: 0, misses: 0, seen: 0 };
				byTag[t].cards += 1;
				byTag[t].seen += s.seen;
				byTag[t].misses += s.misses;
				if(s.box >= 2)
					byTag[t].solid += 1;
			}
			const tags = Object.keys(byTag).sort();
			if(tags.length === 0)
			{
				host.innerHTML = "<p class=\"deck-empty\">No self-review data in this browser yet. Grade a few cards in the review lesson and this table fills in.</p>";
				continue;
			}
			let rows = "";
			for(const t of tags)
			{
				const s = byTag[t];
				rows += "<tr><td>" + escapeText(t) + "</td><td>" + s.cards + "</td><td>" + s.solid + "</td><td>" + s.misses + "</td></tr>";
			}
			host.innerHTML = "<div class=\"table-scroll\"><table><thead><tr><th>Tag</th><th>Cards graded</th><th>Solid ≥ 2 times in a row</th><th>Total misses</th></tr></thead><tbody>" + rows + "</tbody></table></div>";
		}
	}

	refreshStats();
})();
