"use strict";

async function api(url, body, method = "POST") {
  const response = await fetch(url, {
    method,
    headers: { "Content-Type": "application/json" },
    body: body === undefined ? undefined : JSON.stringify(body),
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    let detail = data.detail || response.statusText;
    if (Array.isArray(detail)) detail = detail.map((d) => d.msg).join("; ");
    throw new Error(detail);
  }
  return data;
}

let toastTimer;
function toast(message, isError = false) {
  const el = document.getElementById("toast");
  el.textContent = message;
  el.className = isError ? "show error" : "show";
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => (el.className = ""), isError ? 6000 : 1500);
}

function fail(error) {
  toast(`${document.body.dataset.errorPrefix}: ${error.message}`, true);
}

function applyProgress(progress) {
  for (const [key, [done, total]] of Object.entries(progress)) {
    const pct = total ? Math.round((100 * done) / total) : 0;
    document.querySelectorAll(`[data-progress="${key}"]`).forEach((el) => (el.textContent = `${done} / ${total}`));
    document.querySelectorAll(`[data-bar="${key}"]`).forEach((el) => (el.style.width = `${pct}%`));
    document.querySelectorAll(`[data-percent="${key}"]`).forEach((el) => (el.textContent = `${pct}%`));
  }
}

// A checkbox in a .task row: toggle at once, undo when saving fails.
async function toggleTask(el, save) {
  const item = el.closest(".task");
  item.classList.toggle("done", el.checked);
  try {
    await save();
  } catch (error) {
    el.checked = !el.checked;
    item.classList.toggle("done", el.checked);
    throw error;
  }
}

function noteBody(form) {
  return {
    text: form.elements.text.value,
    skills: [...form.elements.skills.selectedOptions].map((option) => option.value),
  };
}

document.addEventListener("change", async (event) => {
  const el = event.target;
  try {
    if (el.matches("input[data-portfolio-item]")) {
      await toggleTask(el, async () => {
        const data = await api("/api/portfolio-item", { id: Number(el.dataset.portfolioItem), done: el.checked });
        applyProgress(data.progress);
      });
    } else if (el.matches("input[data-skill-task]")) {
      await toggleTask(el, async () => {
        const data = await api("/api/skill-task", { id: Number(el.dataset.skillTask), done: el.checked });
        applySkillState(data);
      });
    }
  } catch (error) {
    fail(error);
  }
});

// The level badge is server-rendered; a changed level reloads the page to refresh it.
function applySkillState(data) {
  const page = document.querySelector("[data-skill]");
  document.querySelectorAll("[data-skill-tasks]").forEach((el) => (el.textContent = `${data.tasks[0]} / ${data.tasks[1]}`));
  for (const [step, done] of Object.entries(data.steps)) {
    document.querySelectorAll(`[data-step="${step}"]`).forEach((el) => el.classList.toggle("done", done));
  }
  const badge = page?.querySelector(".level-badge");
  if (badge && badge.textContent.trim() !== `L${data.level}`) location.reload();
}

function showQuizResult(form, data) {
  for (const answer of data.answers) {
    const question = form.querySelector(`[data-question="${answer.id}"]`);
    question.classList.add(answer.ok ? "ok" : "wrong");
    question.querySelectorAll("[data-option]").forEach((label) => {
      const index = Number(label.dataset.option);
      label.classList.toggle("right", index === answer.right);
      label.classList.toggle("chosen-wrong", index === answer.chosen && !answer.ok);
      label.querySelector("input").disabled = true;
    });
    const why = question.querySelector(".why");
    if (answer.why) {
      why.innerHTML = answer.why; // server-rendered Markdown (raw HTML disabled)
      why.hidden = false;
    }
  }
  const result = form.querySelector(".quiz-result");
  const verdict = data.passed ? form.dataset.passed : form.dataset.failed;
  result.textContent = `${data.correct} / ${data.total} — ${verdict}`;
  result.classList.toggle("passed", data.passed);
  result.hidden = false;
  form.querySelector('button[type="submit"]').hidden = true;
  result.scrollIntoView({ behavior: "smooth", block: "center" });
}

document.addEventListener("input", (event) => {
  const el = event.target;
  if (el.matches("textarea[data-min]")) {
    const counter = el.closest("form").querySelector("[data-chars]");
    counter.textContent = `${el.value.trim().length} / ${el.dataset.min}`;
  }
});

document.addEventListener("submit", async (event) => {
  const form = event.target;
  if (form.matches("[data-quiz]")) {
    event.preventDefault();
    const answers = {};
    let missing = false;
    form.querySelectorAll("[data-question]").forEach((question) => {
      const chosen = question.querySelector("input:checked");
      if (chosen) answers[question.dataset.question] = Number(chosen.value);
      else missing = true;
    });
    if (missing) {
      toast(form.dataset.answerAll, true);
      return;
    }
    try {
      showQuizResult(form, await api(form.dataset.quiz, { answers }));
    } catch (error) {
      fail(error);
    }
  } else if (form.matches("[data-project]")) {
    event.preventDefault();
    const done = event.submitter?.dataset.done === "true";
    try {
      await api(`/api/skill/${form.dataset.project}/project`, { url: form.elements.url.value, done });
      location.reload();
    } catch (error) {
      fail(error);
    }
  } else if (form.matches("[data-explanation]")) {
    event.preventDefault();
    try {
      await api(`/api/skill/${form.dataset.explanation}/explanation`, { text: form.elements.text.value });
      location.reload();
    } catch (error) {
      fail(error);
    }
  } else if (form.matches("[data-repo]")) {
    event.preventDefault();
    try {
      await api(`/api/portfolio/${form.dataset.repo}/repo`, { url: form.elements.url.value });
      location.reload();
    } catch (error) {
      fail(error);
    }
  } else if (form.matches("[data-note-create]")) {
    event.preventDefault();
    try {
      await api("/api/journal", noteBody(form));
      location.reload();
    } catch (error) {
      fail(error);
    }
  } else if (form.matches("[data-note-update]")) {
    event.preventDefault();
    try {
      await api(`/api/journal/${form.dataset.noteUpdate}`, noteBody(form));
      location.reload();
    } catch (error) {
      fail(error);
    }
  }
});

document.addEventListener("click", async (event) => {
  const el = event.target.closest("button");
  if (!el) return;
  const note = el.closest("[data-note]");
  if (!note) return;
  if (el.matches("[data-note-edit]") || el.matches("[data-note-cancel]")) {
    const editing = el.matches("[data-note-edit]");
    note.querySelector(".note-view").hidden = editing;
    note.querySelector("[data-note-update]").hidden = !editing;
    if (editing) note.querySelector("textarea").focus();
  } else if (el.matches("[data-note-delete]")) {
    // First click arms the button, the second one deletes.
    if (!el.dataset.armed) {
      el.dataset.armed = "1";
      el.textContent = el.dataset.confirm;
      return;
    }
    try {
      await api(`/api/journal/${note.dataset.note}`, undefined, "DELETE");
      location.reload();
    } catch (error) {
      fail(error);
    }
  }
});

document.querySelectorAll('a[href^="http"]').forEach((a) => {
  a.target = "_blank";
  a.rel = "noopener noreferrer";
});

// A link to /portfolio#<project> opens that project's collapsed card.
function openHashedProject() {
  const target = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
  const details = target && target.querySelector(":scope > details");
  if (details) details.open = true;
}
openHashedProject();
window.addEventListener("hashchange", openHashedProject);
