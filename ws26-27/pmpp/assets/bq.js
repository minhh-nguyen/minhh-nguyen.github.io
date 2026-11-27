/* bq.js — click-to-answer questions (multiple choice and true/false), same behaviour as the FOMO course.
   Markup:
   <div class="bq" data-answer="1">
     <p class="q">Question?</p>
     <button class="opt">A</button> <button class="opt">B</button> …
     <p class="why">Explanation, shown after answering.</p>
   </div>
   data-answer is the 0-based index of the correct option. */
document.querySelectorAll(".bq").forEach(function (quiz) {
	var answer = parseInt(quiz.dataset.answer, 10);
	var opts = quiz.querySelectorAll("button.opt");
	opts.forEach(function (btn, i) {
		btn.addEventListener("click", function () {
			opts.forEach(function (b, j) {
				b.disabled = true;
				if (j === answer)
					b.classList.add("right");
			});
			if (i !== answer)
				btn.classList.add("wrong");
			quiz.classList.add("done");
		});
	});
});
