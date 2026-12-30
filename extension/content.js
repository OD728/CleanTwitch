// clean.css always applies. The popup toggles only switch on when their name
// is listed in the data-cleantwitch attribute on <html>.
const apply = (enabled = []) => {
  document.documentElement.dataset.cleantwitch = enabled.join(" ");
};

chrome.storage.local.get("enabled").then(({ enabled }) => apply(enabled));
chrome.storage.onChanged.addListener((changes) => {
  if (changes.enabled) apply(changes.enabled.newValue);
});
