// ==========================
// Image preview
// ==========================

const preview = document.querySelector("#image_preview");
const input = document.querySelector("#comment_image");

input.addEventListener("change", () => {
  const file = input.files[0];

  if (!file) return;

  const imageURL = URL.createObjectURL(file);

  preview.src = imageURL;
});