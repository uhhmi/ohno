// ==========================
// Modal
// ==========================

const modal = document.querySelector("#modal");
const openModal = document.querySelector(".modal__opener");
const closeModal = document.querySelector(".modal__close");

const preview = document.querySelector("#image--preview");
const input = document.querySelector("#modal--image");

const commentContent = document.querySelector("#modal--content");
const characterCount = document.querySelector("#character--count");

const replyButtons = document.querySelectorAll(".comment--reply-trigger");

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

input.addEventListener("change", () => {
  const file = input.files[0];

  if (!file) return;

  const imageURL = URL.createObjectURL(file);

  preview.src = imageURL;
});

// ========================
// Comment References
// ========================


replyButtons.forEach((button) => {
    button.addEventListener("click", () => {
        const postId = button.dataset.postId;
        const reference = `>>${postId} `;

        if (commentContent.value.length + reference.length > 4000) {
            return;
        }

        commentContent.value += reference;

        modal.showModal();
        commentContent.focus();
    });
});

// ====================
// Character counter
// ====================

const MAX_LENGTH = 4000;

commentContent.addEventListener("input", () => {
    const remaining = MAX_LENGTH - commentContent.value.length;

    characterCount.textContent = `4000 / ${remaining}`;

    characterCount.classList.toggle("limit-warning", remaining <= 200);
});
