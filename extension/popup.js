const form = document.getElementById("options");

(async () => {
  const options = await (await fetch("options.json")).json();
  const { enabled = [] } = await chrome.storage.local.get("enabled");
  for (const { name, label } of options) {
    const input = document.createElement("input");
    input.type = "checkbox";
    input.name = name;
    input.checked = enabled.includes(name);
    const row = document.createElement("label");
    row.append(label, input);
    form.append(row);
  }
})();

form.addEventListener("change", () => {
  const enabled = [...form.querySelectorAll("input:checked")].map((i) => i.name);
  chrome.storage.local.set({ enabled });
});
