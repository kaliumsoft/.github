// Moves the cobalt glass over the flame: by pointer in both axes, by slider (and keyboard) sideways.
{
  const svg = document.getElementById("flame"), pane = document.getElementById("pane");
  const clip = document.getElementById("lens-rect"), slider = document.getElementById("glass");
  const MAX_X = 340, MAX_Y = 220;
  let x = +slider.value, y = 60, grab = null;

  const place = (nx, ny) => {
    x = Math.min(MAX_X, Math.max(0, nx));
    y = Math.min(MAX_Y, Math.max(0, ny));
    pane.setAttribute("transform", `translate(${x} ${y})`);
    clip.setAttribute("x", x);
    clip.setAttribute("y", y);
    slider.value = x;
  };
  const point = e => new DOMPoint(e.clientX, e.clientY).matrixTransform(svg.getScreenCTM().inverse());

  slider.addEventListener("input", () => place(+slider.value, y));
  pane.addEventListener("pointerdown", e => {
    const p = point(e);
    grab = { x: p.x - x, y: p.y - y };
    pane.setPointerCapture(e.pointerId);
  });
  pane.addEventListener("pointermove", e => {
    if (!grab) return;
    const p = point(e);
    place(p.x - grab.x, p.y - grab.y);
  });
  for (const end of ["pointerup", "pointercancel"]) pane.addEventListener(end, () => { grab = null; });
  place(x, y);
}
