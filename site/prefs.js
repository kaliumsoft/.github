// Follows the visitor's system theme and browser language until they choose. Runs in <head>, before the first paint.
{
  // Only English pages carry data-es, so a link to a Spanish page always opens in Spanish.
  const spanish = document.currentScript.dataset.es;
  const root = document.documentElement;
  const apply = theme => {
    root.dataset.theme = theme;
    document.querySelector("meta[name=theme-color]").content = getComputedStyle(root).getPropertyValue("--field").trim();
  };
  // Storage throws when the browser blocks it. The toggle then lasts for this page only.
  let saved = null;
  try {
    saved = localStorage.getItem("theme");
    // Inside the try: without storage, the redirect would undo every click on "English".
    const lang = localStorage.getItem("lang") ?? navigator.languages.find(l => /^(en|es)\b/i.test(l));
    if (spanish && /^es\b/i.test(lang)) location.replace(spanish + location.hash);
  } catch {}
  const system = matchMedia("(prefers-color-scheme: light)");
  if ((saved ?? (system.matches ? "light" : "dark")) === "light") apply("light");
  system.addEventListener("change", () => { if (!saved) apply(system.matches ? "light" : "dark"); });

  document.addEventListener("DOMContentLoaded", () => {
    const button = document.getElementById("theme");
    button.hidden = false;
    button.addEventListener("click", () => {
      const theme = root.dataset.theme === "light" ? "dark" : "light";
      apply(theme);
      saved = theme;
      try { localStorage.setItem("theme", theme); } catch {}
    });
    // auxclick covers opening the link in a new tab.
    for (const link of document.querySelectorAll("a[hreflang]")) for (const type of ["click", "auxclick"])
      link.addEventListener(type, () => { try { localStorage.setItem("lang", link.hreflang); } catch {} });

    // Scroll one screen without changing the address or browser history.
    const jump = document.createElement("div");
    jump.className = "jump";
    const [up, down] = root.lang === "es" ? ["Subir una página", "Bajar una página"] : ["Page up", "Page down"];
    for (const [direction, label, path] of [[-1, up, "M12 19V5M5 12l7-7 7 7"], [1, down, "M12 5v14M5 12l7 7 7-7"]]) {
      const arrow = document.createElement("button");
      arrow.type = "button";
      arrow.title = arrow.ariaLabel = label;
      arrow.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${path}"/></svg>`;
      arrow.addEventListener("click", () => window.scrollBy(0, direction * root.clientHeight));
      jump.append(arrow);
    }
    document.body.append(jump);
    const updateArrows = () => {
      jump.firstElementChild.hidden = scrollY <= 0;
      jump.lastElementChild.hidden = scrollY + root.clientHeight >= root.scrollHeight - 1;
    };
    addEventListener("scroll", updateArrows, { passive: true });
    addEventListener("resize", updateArrows);
    new ResizeObserver(updateArrows).observe(document.body);
    updateArrows();

    // Marks the section being read in the list beside a long page.
    const links = [...document.querySelectorAll(".side a")];
    if (links.length) {
      const mark = () => {
        const end = scrollY + innerHeight >= root.scrollHeight - 2;
        const now = end ? links.at(-1) : links.findLast(a => document.querySelector(a.hash).getBoundingClientRect().top < innerHeight / 4);
        for (const a of links) a === now ? a.setAttribute("aria-current", "true") : a.removeAttribute("aria-current");
      };
      addEventListener("scroll", mark, { passive: true });
      mark();
    }

    // A copy button on each code block, and on each command marked data-copy.
    const [copyLabel, copied, failed] = root.lang === "es" ? ["Copiar", "Copiado", "No se ha podido copiar. Copia el texto seleccionado."]
      : ["Copy", "Copied", "Copying failed. Copy the selected text instead."];
    for (const code of document.querySelectorAll("pre>code,code[data-copy]")) {
      const text = code.textContent;
      const copy = document.createElement("button"), status = document.createElement("span");
      copy.type = "button";
      copy.className = "copy";
      copy.title = copyLabel;
      copy.setAttribute("aria-label", copyLabel);
      copy.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 9h11v11H9zM5 15H4V4h11v1"/><path d="M5 12l5 5 9-10"/></svg>';
      status.className = "copy-status";
      status.setAttribute("role", "status");
      const box = code.closest("pre,.software code");
      if (box) {
        const block = document.createElement("div");
        block.className = "code";
        box.replaceWith(block);
        block.append(box, copy, status);
      } else {
        code.append(copy);
        code.after(status);
      }
      copy.addEventListener("click", async () => {
        let done = true;
        try { await navigator.clipboard.writeText(text); }
        // No clipboard on plain HTTP pages, such as a preview on another computer.
        catch { getSelection().selectAllChildren(code); done = document.execCommand("copy"); }
        status.textContent = done ? copied : failed;
        for (const e of [copy, status]) e.classList.toggle("done", done);
        clearTimeout(copy.timer);
        copy.timer = setTimeout(() => { status.textContent = ""; copy.classList.remove("done"); }, 2500);
      });
    }
  });
}
