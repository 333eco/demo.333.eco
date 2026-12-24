// The boards' few live parts, so the shelf can be tried by hand: touch a spine and it leans out. Nothing is sent anywhere.
const q = (s) => document.querySelector(s), row = q(".row"), tag = q(".tag");
if (row) {
  row.addEventListener("click", (e) => {
    const b = e.target.closest(".b"); if (!b) return;
    e.preventDefault(); if (b.classList.contains("out")) return;
    row.parentElement.classList.remove("lean"); row.querySelector(".b.out")?.classList.remove("out"); b.classList.add("out");
    tag.href = b.href; tag.querySelector("b").textContent = b.title; tag.querySelector("time").textContent = b.dataset.d;
    tag.querySelector(".s").textContent = b.dataset.s; tag.querySelector(".dot").className = "dot " + b.dataset.k; tag.querySelector(".pill").hidden = !b.classList.contains("held");
  });
  const at = row.querySelector("[data-start]"); if (at) row.scrollLeft = at.offsetLeft - row.clientWidth / 2;
  document.querySelectorAll("[data-go]").forEach((x) => x.addEventListener("click", () => row.scrollBy({ left: x.dataset.go * row.clientWidth * .8, behavior: "smooth" })));
}
document.querySelectorAll("[data-copy]").forEach((x) => x.addEventListener("click", async () => { try { await navigator.clipboard.writeText(x.dataset.copy); q(".toast").hidden = false; setTimeout(() => { q(".toast").hidden = true; }, 2200); } catch { /* a wall frame may refuse */ } }));
document.querySelectorAll("[data-theme]").forEach((x) => x.addEventListener("click", () => { const t = x.dataset.theme, d = t === "dark" || (t === "auto" && matchMedia("(prefers-color-scheme:dark)").matches); document.documentElement.classList.toggle("dark", d); document.querySelectorAll("[data-theme]").forEach((y) => y.setAttribute("aria-pressed", y === x)); }));
