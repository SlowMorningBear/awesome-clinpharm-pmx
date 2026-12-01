const filters = document.querySelector("#resource-filters");
const search = document.querySelector("#query");
const topic = document.querySelector("#topic");
const count = document.querySelector("#resource-count");
const empty = document.querySelector("#resource-empty");

const normalize = (text) => text.normalize("NFKC").toLocaleLowerCase().trim();
const cards = Array.from(document.querySelectorAll("#resource-results [data-topic]"), (element) => ({
  element,
  topic: element.dataset.topic,
  searchable: normalize(element.textContent + " " + element.dataset.source),
}));

function applyFilters() {
  const terms = normalize(search.value).split(/\s+/).filter(Boolean);
  let matches = 0;

  for (const card of cards) {
    const visible = (!topic.value || card.topic === topic.value)
      && terms.every((term) => card.searchable.includes(term));
    card.element.hidden = !visible;
    if (visible) {
      matches += 1;
    }
  }

  const template = matches === 1 ? count.dataset.singular : count.dataset.template;
  count.textContent = template.replace("{count}", matches);
  empty.hidden = matches > 0;
}

function updateFilters() {
  applyFilters();
  const url = new URL(window.location.href);
  for (const [parameter, value] of [["q", search.value.trim()], ["topic", topic.value]]) {
    if (value) {
      url.searchParams.set(parameter, value);
    } else {
      url.searchParams.delete(parameter);
    }
  }
  if (url.href !== window.location.href) {
    window.history.replaceState(null, "", url);
  }
}

function readFilters() {
  const values = new URLSearchParams(window.location.search);
  search.value = (values.get("q") || "").slice(0, search.maxLength);
  const selectedTopic = values.get("topic");
  topic.value = Array.from(topic.options).some((option) => option.value === selectedTopic)
    ? selectedTopic
    : "";
  applyFilters();
}

filters.addEventListener("submit", (event) => {
  event.preventDefault();
  updateFilters();
});
search.addEventListener("input", updateFilters);
topic.addEventListener("change", updateFilters);
filters.addEventListener("reset", (event) => {
  event.preventDefault();
  search.value = "";
  topic.value = "";
  updateFilters();
  search.focus();
});
window.addEventListener("popstate", readFilters);

readFilters();
filters.hidden = false;
