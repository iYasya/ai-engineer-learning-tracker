"use strict";

async function api(url, body, method = "POST") {
  const response = await fetch(url, {
    method,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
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

// A select whose change failed to save goes back to the value the page was rendered with.
async function revertOnError(select, save) {
  try {
    await save();
  } catch (error) {
    select.value = [...select.options].find((option) => option.defaultSelected)?.value ?? select.value;
    throw error;
  }
}

async function saveAndConfirm(url, body) {
  await api(url, body);
  toast(document.body.dataset.saved);
}

document.addEventListener("change", async (event) => {
  const el = event.target;
  try {
    if (el.matches("input[data-task]")) {
      const item = el.closest(".task");
      item.classList.toggle("done", el.checked);
      try {
        const data = await api("/api/task", { id: Number(el.dataset.task), done: el.checked });
        applyProgress(data.progress);
      } catch (error) {
        el.checked = !el.checked;
        item.classList.toggle("done", el.checked);
        throw error;
      }
    } else if (el.matches("select[data-week-status]")) {
      await revertOnError(el, () =>
        api(`/api/week/${el.dataset.weekStatus}/status`, { status: el.value }),
      );
      location.reload();
    } else if (el.matches("select[data-competency]")) {
      await revertOnError(el, () =>
        saveAndConfirm("/api/competency", { id: Number(el.dataset.competency), score: Number(el.value) }),
      );
      location.reload();
    } else if (el.matches("input[data-setting]")) {
      await saveAndConfirm("/api/setting", { key: el.dataset.setting, value: el.value });
    }
  } catch (error) {
    fail(error);
  }
});

document.addEventListener("submit", async (event) => {
  const form = event.target;
  if (form.matches("[data-time-form]")) {
    event.preventDefault();
    const data = new FormData(form);
    try {
      await api("/api/time", {
        day: data.get("day"),
        week: Number(data.get("week")),
        hours: Number(data.get("hours")),
        category_id: data.get("category_id") ? Number(data.get("category_id")) : null,
        description: data.get("description"),
      });
      location.reload();
    } catch (error) {
      fail(error);
    }
  } else if (form.matches(".review-form")) {
    event.preventDefault();
    const panel = form.closest("[data-review]");
    try {
      await api(`/api/review/${panel.dataset.review}`, { text: form.elements.text.value });
      location.reload();
    } catch (error) {
      fail(error);
    }
  }
});

document.addEventListener("click", async (event) => {
  const el = event.target.closest("button");
  if (!el) return;
  if (el.matches("[data-review-edit]") || el.matches("[data-review-cancel]")) {
    const panel = el.closest("[data-review]");
    const editing = el.matches("[data-review-edit]");
    panel.querySelector(".review-view").hidden = editing;
    panel.querySelector(".review-form").hidden = !editing;
    if (editing) panel.querySelector("textarea").focus();
  } else if (el.matches("[data-delete-entry]")) {
    if (!window.confirm(el.dataset.confirm)) return;
    try {
      await api(`/api/time/${el.dataset.deleteEntry}`, undefined, "DELETE");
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
