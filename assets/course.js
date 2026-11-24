/* course.js — shared behaviour: instant quiz grading.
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
})();
