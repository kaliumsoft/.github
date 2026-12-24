// Opens a screenshot link in a dialog. Without this script, the link opens the image file.
{
  const box = document.createElement("dialog");
  box.className = "lightbox";
  box.innerHTML = '<button type="button" class="button">Close</button><img alt="">';
  if (document.documentElement.lang === "es") box.querySelector("button").textContent = "Cerrar";
  const big = box.querySelector("img");
  document.body.append(box);
  box.addEventListener("click", () => box.close());
  for (const link of document.querySelectorAll("a.zoom")) link.addEventListener("click", e => {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    big.src = link.href;
    big.alt = link.firstElementChild.alt;
    box.showModal();
  });
}
