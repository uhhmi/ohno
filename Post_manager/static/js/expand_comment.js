// ====================
// Collapse & Expand
// ====================

const commentContents = document.querySelectorAll(".comment--content");

commentContents.forEach((content) => {
    const expandButton = content.nextElementSibling;
    const expandSpan = expandButton.querySelector(".comment--expand-span");

    if (content.scrollHeight > content.clientHeight) {
        expandButton.hidden = false;
    }

    expandButton.addEventListener("click", () => {
        content.classList.toggle("is-expanded");

        expandSpan.textContent =
            content.classList.contains("is-expanded")
                ? "Reducir"
                : "Expandir";
    });
});