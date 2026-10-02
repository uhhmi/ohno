const imageContainers = document.querySelectorAll(
    '.articlePost__imgContainer'
);

imageContainers.forEach((container) => {
    const image = container.querySelector('.articlePost__articleImg');

    image.addEventListener('click', () => {
        container.classList.toggle('is-expanded');
    });
});