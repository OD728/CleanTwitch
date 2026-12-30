// Add the CSS the way Stylus does: as a <style> at the very end of the page.
// It then wins and loses against Twitch and FrankerFaceZ rules just like the CSS version.
const style = document.createElement("style");
style.id = "cleantwitch";
style.textContent = CLEAN_CSS;
const moveToEnd = () => document.documentElement.append(style);
moveToEnd();
document.addEventListener("DOMContentLoaded", moveToEnd);

// The popup toggles only switch on when their name is listed in the
// data-cleantwitch attribute on <html>.
const apply = (enabled = []) => {
  document.documentElement.dataset.cleantwitch = enabled.join(" ");
};

chrome.storage.local.get("enabled").then(({ enabled }) => apply(enabled));
chrome.storage.onChanged.addListener((changes) => {
  if (changes.enabled) apply(changes.enabled.newValue);
});
