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
  });
}
