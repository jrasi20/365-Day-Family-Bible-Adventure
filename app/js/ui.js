// Small rendering helpers: escaping, icons, toasts, announcements and accessible dialogs.

export const $ = (s, r = document) => r.querySelector(s);
export const $$ = (s, r = document) => [...r.querySelectorAll(s)];

const ESC = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" };
export const esc = v => String(v ?? "").replace(/[&<>"']/g, c => ESC[c]);
export const icon = (name, cls = "") => `<svg class="ic ${cls}" aria-hidden="true" focusable="false"><use href="#i-${name}"/></svg>`;

export function announce(text) {
  const a = $("#announce");
  a.textContent = "";
  setTimeout(() => { a.textContent = text; }, 40);
}

let toastTimer;
export function toast(text, { ms = 2600 } = {}) {
  const t = $("#toast");
  t.textContent = text; t.hidden = false; t.classList.remove("out");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { t.classList.add("out"); setTimeout(() => { t.hidden = true; }, 300); }, ms);
}

export function fmtDate(iso, opts = { month: "short", day: "numeric", year: "numeric" }) {
  if (!iso) return "";
  const [y, m, d] = String(iso).slice(0, 10).split("-").map(Number);
  if (!y) return "";
  return new Date(y, m - 1, d).toLocaleDateString(undefined, opts);
}

/**
 * Accessible modal dialog. Traps focus, closes on Escape / backdrop, restores focus to the opener.
 * Returns { el, close } ; `onClose(value)` receives what close() was called with.
 */
const stack = [];
export function dialog(html, { label = "Dialog", className = "", onClose, dismissible = true } = {}) {
  const opener = document.activeElement;
  const wrap = document.createElement("div");
  wrap.className = `dlg-wrap ${className}`;
  wrap.innerHTML = `<div class="dlg-backdrop"></div><div class="dlg" role="dialog" aria-modal="true" aria-label="${esc(label)}" tabindex="-1">${html}</div>`;
  $("#layer").appendChild(wrap);
  const box = $(".dlg", wrap);
  document.body.classList.add("has-dialog");
  $("#root").setAttribute("inert", "");
  let closed = false;
  const focusables = () => $$('button:not([disabled]),[href],input:not([disabled]),select,textarea,[tabindex]:not([tabindex="-1"])', box).filter(e => e.offsetParent !== null);
  const key = e => {
    if (stack[stack.length - 1] !== api) return;
    if (e.key === "Escape" && dismissible) { e.preventDefault(); api.close(null); }
    if (e.key === "Tab") {
      const f = focusables(); if (!f.length) return;
      const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  };
  document.addEventListener("keydown", key);
  if (dismissible) $(".dlg-backdrop", wrap).addEventListener("click", () => api.close(null));
  const api = {
    el: box,
    close(value) {
      if (closed) return; closed = true;
      document.removeEventListener("keydown", key);
      stack.splice(stack.indexOf(api), 1);
      wrap.classList.add("closing");
      setTimeout(() => wrap.remove(), 220);
      if (!stack.length) { document.body.classList.remove("has-dialog"); $("#root").removeAttribute("inert"); }
      try { opener?.focus?.({ preventScroll: true }); } catch {}
      onClose?.(value);
    }
  };
  stack.push(api);
  requestAnimationFrame(() => { (box.querySelector("[autofocus]") || focusables()[0] || box).focus({ preventScroll: true }); });
  return api;
}

export function confirmDialog({ title, body, confirm = "Yes", cancel = "Cancel", danger = false }) {
  return new Promise(resolve => {
    const d = dialog(`<h2 class="dlg-title">${esc(title)}</h2><div class="dlg-body">${body}</div>
      <div class="dlg-actions"><button class="btn ghost" data-v="0" type="button">${esc(cancel)}</button>
      <button class="btn ${danger ? "danger" : "primary"}" data-v="1" type="button" autofocus>${esc(confirm)}</button></div>`,
    { label: title, onClose: v => resolve(!!v) });
    d.el.addEventListener("click", e => { const b = e.target.closest("[data-v]"); if (b) d.close(b.dataset.v === "1"); });
  });
}

export function download(filename, text, type = "application/json") {
  const blob = new Blob([text], { type });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url; a.download = filename; a.rel = "noopener";
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 4000);
}

/** <img> that quietly disappears if an optional art file hasn't been added yet */
export const optImg = (src, alt = "", cls = "") =>
  `<img class="${cls}" src="${esc(src)}" alt="${esc(alt)}" loading="lazy" decoding="async" onerror="this.remove()">`;
