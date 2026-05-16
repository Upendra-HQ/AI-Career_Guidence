const steps = Array.from(document.querySelectorAll(".step"));
const currentStep = document.getElementById("currentStep");
const totalSteps = document.getElementById("totalSteps");
const progressFill = document.getElementById("progressFill");
const stepHint = document.getElementById("stepHint");
let current = 0;

if (totalSteps) {
  totalSteps.textContent = steps.length;
}

function showError(step, message) {
  let error = step.querySelector(".form-error");
  if (!error) {
    error = document.createElement("p");
    error.className = "form-error";
    step.insertBefore(error, step.querySelector(".nav"));
  }
  error.textContent = message;
}

function clearError(step) {
  const error = step.querySelector(".form-error");
  if (error) {
    error.remove();
  }
}

function groupedRequiredFields(step) {
  const required = Array.from(step.querySelectorAll("input[required]"));
  return [...new Set(required.map((input) => input.name))];
}

function validate(step) {
  for (const name of groupedRequiredFields(step)) {
    const fields = Array.from(step.querySelectorAll(`[name="${CSS.escape(name)}"]`));
    const type = fields[0].type;
    if ((type === "radio" || type === "checkbox") && !fields.some((field) => field.checked)) {
      showError(step, "Please select at least one option in each required section.");
      return false;
    }
    if (type !== "radio" && type !== "checkbox" && !fields[0].value.trim()) {
      showError(step, "Please complete the required field.");
      fields[0].focus();
      return false;
    }
  }
  clearError(step);
  return true;
}

function showStep(index) {
  current = index;
  steps.forEach((step, idx) => step.classList.toggle("active", idx === current));
  if (currentStep) {
    currentStep.textContent = current + 1;
  }
  if (progressFill) {
    progressFill.style.width = `${((current + 1) / steps.length) * 100}%`;
  }
  if (stepHint) {
    stepHint.textContent = steps[current].dataset.title || "";
  }
  window.scrollTo({ top: 0, behavior: "smooth" });
}

document.querySelectorAll(".next").forEach((button) => {
  button.addEventListener("click", () => {
    if (!validate(steps[current])) {
      return;
    }
    if (current < steps.length - 1) {
      showStep(current + 1);
    }
  });
});

document.querySelectorAll(".prev").forEach((button) => {
  button.addEventListener("click", () => {
    if (current > 0) {
      clearError(steps[current]);
      showStep(current - 1);
    }
  });
});

document.getElementById("quizForm")?.addEventListener("submit", (event) => {
  if (!validate(steps[current])) {
    event.preventDefault();
  }
});

document.querySelectorAll("input").forEach((input) => {
  input.addEventListener("change", () => clearError(steps[current]));
  input.addEventListener("input", () => clearError(steps[current]));
});

showStep(0);
