// ==========================
// Image preview
// ==========================

const preview = document.querySelector("#arc_article--preview");
const input = document.querySelector("#arc__articleImage--input");

input.addEventListener("change", () => {
  const file = input.files[0];

  if (!file) return;

  const imageURL = URL.createObjectURL(file);

  preview.src = imageURL;
});