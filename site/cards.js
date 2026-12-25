// Group the existing content so both faces size the card, even with larger text.
for (const card of document.querySelectorAll(".software li")) {
  const [front, details, example] = card.children;
  const back = document.createElement("div");
  back.className = "back";
  const title = document.createElement("div");
  title.className = "card-title";
  title.setAttribute("aria-hidden", "true");
  title.textContent = front.querySelector("h3").textContent;

  const shots = [...front.querySelectorAll(".zoom")];
  const zoom = document.createElement("button");
  zoom.type = "button";
  zoom.textContent = shots[0].title;
  zoom.addEventListener("click", () => shots.find(link => link.offsetWidth).click());
  details.querySelector(".links").append(zoom);
  back.append(title, details, example);
  card.append(back);
  card.classList.add("flip");
}
