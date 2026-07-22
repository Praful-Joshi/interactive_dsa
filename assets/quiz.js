// Shared interactive components for the DSA teaching workspace.
// Four widgets, all zero-dependency, all initialized on DOMContentLoaded:
//   .quiz       — multiple choice with immediate correct/incorrect feedback
//   .flashcard  — click-to-reveal recall practice
//   .timer-widget — countdown for timed practice problems
//   .fillblank  — type-the-exact-syntax recall, checked against data-answer

function initQuizzes() {
  document.querySelectorAll(".quiz").forEach((quiz) => {
    const options = quiz.querySelectorAll(".quiz-option");
    const feedback = quiz.querySelector(".quiz-feedback");
    options.forEach((btn) => {
      btn.addEventListener("click", () => {
        if (btn.disabled) return;
        const isCorrect = btn.dataset.correct === "true";
        options.forEach((b) => {
          b.disabled = true;
          if (b.dataset.correct === "true") b.classList.add("correct");
        });
        if (!isCorrect) btn.classList.add("incorrect");
        if (feedback) {
          feedback.textContent = isCorrect
            ? (quiz.dataset.correctMsg || "Correct.")
            : (quiz.dataset.incorrectMsg || "Not quite — the correct answer is highlighted above.");
        }
      });
    });
  });
}

function initFlashcards() {
  document.querySelectorAll(".flashcard").forEach((card) => {
    card.addEventListener("click", () => {
      card.classList.toggle("revealed");
    });
  });
}

function initTimers() {
  document.querySelectorAll(".timer-widget").forEach((widget) => {
    const totalSeconds = parseInt(widget.dataset.seconds || "300", 10);
    let remaining = totalSeconds;
    let intervalId = null;
    const display = widget.querySelector(".timer-display");
    const startBtn = widget.querySelector("[data-timer-start]");
    const resetBtn = widget.querySelector("[data-timer-reset]");

    function render() {
      const m = Math.floor(Math.max(remaining, 0) / 60).toString().padStart(2, "0");
      const s = Math.max(remaining, 0) % 60;
      display.textContent = `${m}:${s.toString().padStart(2, "0")}`;
      if (remaining <= 0) display.style.color = "var(--color-accent)";
    }

    startBtn.addEventListener("click", () => {
      if (intervalId) {
        clearInterval(intervalId);
        intervalId = null;
        startBtn.textContent = "Resume";
        return;
      }
      startBtn.textContent = "Pause";
      intervalId = setInterval(() => {
        remaining -= 1;
        render();
        if (remaining <= 0) {
          clearInterval(intervalId);
          intervalId = null;
          startBtn.textContent = "Start";
        }
      }, 1000);
    });

    resetBtn.addEventListener("click", () => {
      clearInterval(intervalId);
      intervalId = null;
      remaining = totalSeconds;
      display.style.color = "";
      startBtn.textContent = "Start";
      render();
    });

    render();
  });
}

function normalizeCode(s) {
  return s.replace(/\s+/g, " ").trim();
}

function initFillBlanks() {
  document.querySelectorAll(".fillblank").forEach((block) => {
    const inputs = block.querySelectorAll(".fillblank-input");
    const checkBtn = block.querySelector(".fillblank-check");
    const feedback = block.querySelector(".fillblank-feedback");

    function check() {
      let allCorrect = true;
      inputs.forEach((input) => {
        const accepted = (input.dataset.answer || "").split("|").map(normalizeCode);
        const given = normalizeCode(input.value);
        const ok = given.length > 0 && accepted.includes(given);
        input.classList.toggle("correct", ok);
        input.classList.toggle("incorrect", !ok);
        if (!ok) allCorrect = false;
      });
      if (feedback) {
        feedback.textContent = allCorrect
          ? (block.dataset.correctMsg || "All correct.")
          : (block.dataset.incorrectMsg || "Not quite yet — check the highlighted blanks.");
      }
    }

    if (checkBtn) checkBtn.addEventListener("click", check);
    inputs.forEach((input) => {
      input.addEventListener("keydown", (e) => {
        if (e.key === "Enter") {
          e.preventDefault();
          check();
        }
      });
      input.addEventListener("input", () => {
        input.classList.remove("correct", "incorrect");
      });
    });
  });
}

document.addEventListener("DOMContentLoaded", () => {
  initQuizzes();
  initFlashcards();
  initTimers();
  initFillBlanks();
});
