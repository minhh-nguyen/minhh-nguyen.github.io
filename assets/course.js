/* course.js — shared behaviour: instant quiz grading and saved progress.
   No external libraries. Works even when opened via file:// */

(() => {
	"use strict";

	/* ---------------- Quiz ---------------- */
	for(const quiz of document.querySelectorAll("[data-quiz]"))
	{
		const button = quiz.querySelector("[data-check]");
		const feedback = quiz.querySelector(".feedback");
		const explain = quiz.querySelector(".explain");
		const answer = quiz.dataset.answer;
		if(!button || !feedback || !answer)
			continue;

		button.addEventListener("click", () => {
			const picked = quiz.querySelector("input[type=radio]:checked");
			if(!picked)
			{
				feedback.textContent = "Pick an answer first.";
				feedback.className = "feedback bad-text";
				return;
			}

			const ok = picked.value === answer;
			feedback.textContent = ok
				? "Correct."
				: "Not yet — re-read the relevant part and try again.";
			feedback.className = "feedback " + (ok ? "ok-text" : "bad-text");

			for(const label of quiz.querySelectorAll(".options label"))
				label.classList.toggle("picked", label.contains(picked));

			if(ok && explain)
				explain.hidden = false;
		});
	}

	/* ---------------- Progress ---------------- */
	const KEY = "pmpp-learn-progress-v1";
	let state = {};
	try
	{
		state = JSON.parse(localStorage.getItem(KEY) || "{}");
	}
	catch(e)
	{
		state = {};
	}

	const boxes = document.querySelectorAll("[data-progress]");
	for(const box of boxes)
	{
		const id = box.dataset.progress;
		box.checked = Boolean(state[id]);
		box.addEventListener("change", () => {
			state[id] = box.checked;
			try
			{
				localStorage.setItem(KEY, JSON.stringify(state));
			}
			catch(e)
			{
				/* private mode: ignore */
			}
			updateProgress();
		});
	}

	function updateProgress()
	{
		const all = document.querySelectorAll("[data-progress]");
		const done = document.querySelectorAll("[data-progress]:checked");
		const bar = document.querySelector("[data-progress-bar]");
		const label = document.querySelector("[data-progress-label]");
		if(bar)
			bar.style.width = all.length ? (100 * done.length / all.length) + "%" : "0%";
		if(label)
			label.textContent = done.length + "/" + all.length;
	}

	updateProgress();
})();
