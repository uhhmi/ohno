// ==========================
// Modal
// ==========================

const modal = document.querySelector("#modal");
const openModal = document.querySelector(".modal__opener");
const closeModal = document.querySelector(".modal_close");

openModal.addEventListener("click", () => {
  modal.show();
});

closeModal.addEventListener("click", () => {
  modal.close();
});


// ==========================
// Draggable
// ==========================

if (modal) {
  const header = modal.querySelector(".modal--header");

  if (header) {
    let isDragging = false;
    let offsetX = 0;
    let offsetY = 0;

    header.addEventListener("mousedown", (e) => {

      // Don't drag when clicking the close button
      if (e.target.closest(".modal_close")) {
        return;
      }

      isDragging = true;

      const rect = modal.getBoundingClientRect();

      offsetX = e.clientX - rect.left;
      offsetY = e.clientY - rect.top;

      header.style.cursor = "grabbing";
    });

    document.addEventListener("mousemove", (e) => {
      if (!isDragging) return;

      const modalWidth = modal.offsetWidth;
      const modalHeight = modal.offsetHeight;

      let x = e.clientX - offsetX;
      let y = e.clientY - offsetY;

      x = Math.max(
        0,
        Math.min(x, window.innerWidth - modalWidth)
      );

      y = Math.max(
        0,
        Math.min(y, window.innerHeight - modalHeight)
      );

      modal.style.left = `${x}px`;
      modal.style.top = `${y}px`;
      modal.style.transform = "none";
    });

    document.addEventListener("mouseup", () => {
      isDragging = false;
      header.style.cursor = "grab";
    });
  }
}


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

// ========================
// Comment References
// ========================

const commentContent = document.querySelector("#comment_content");

const replyButtons = document.querySelectorAll(".reply_button");

replyButtons.forEach((button) => {
    button.addEventListener("click", () => {
        const posterId = button.dataset.posterId;
        const targetId = button.dataset.commentId ?? button.dataset.articleId;

        const reference = `>>${posterId}${targetId} `;

        commentContent.value += reference;

        modal.showModal();
        commentContent.focus();
    });
});