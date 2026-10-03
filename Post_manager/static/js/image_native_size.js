const imageContainers = document.querySelectorAll(
    '.articlePost__imgContainer, .comment--imgContainer'
);

imageContainers.forEach((container) => {
    const image = container.querySelector('img');

    image.addEventListener('click', () => {
        container.classList.toggle('is-expanded');
    });
});