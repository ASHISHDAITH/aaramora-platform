(() => {
  "use strict";

  const init = () => {
    const search = document.getElementById("problem-search");
    const category = document.getElementById("problem-category");
    const clear = document.getElementById("problem-clear");
    const count = document.getElementById("problem-result-count");
    const empty = document.getElementById("problem-no-results");
    const cards = Array.from(document.querySelectorAll("[data-problem-card]"));

    if (!search || !category || !clear || !count || !empty || !cards.length) return;

    const update = () => {
      const terms = search.value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
      const selected = category.value;
      let visible = 0;

      cards.forEach((card) => {
        const text = card.textContent.toLocaleLowerCase();
        const categoryMatches = selected === "all" || card.dataset.category === selected;
        const textMatches = terms.every((term) => text.includes(term));
        const show = categoryMatches && textMatches;
        card.hidden = !show;
        if (show) visible += 1;
      });

      count.textContent = visible === cards.length
        ? "Showing all " + cards.length + " guides"
        : "Showing " + visible + " of " + cards.length + " guides";
      empty.hidden = visible !== 0;
    };

    search.addEventListener("input", update);
    category.addEventListener("change", update);
    clear.addEventListener("click", () => {
      search.value = "";
      category.value = "all";
      update();
      search.focus();
    });

    update();
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init, { once: true });
  } else {
    init();
  }
})();
