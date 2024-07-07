document.addEventListener('DOMContentLoaded', function() {
    const selectElement = document.getElementById('id_categories');
    const selectedCategoriesDiv = document.getElementById('selectedCategories');

    selectElement.addEventListener('change', function() {
        selectedCategoriesDiv.innerHTML = '';

        const selectedOptions = selectElement.selectedOptions;
        for (let i = 0; i < selectedOptions.length; i++) {
            const category = selectedOptions[i].textContent;
            const tag = document.createElement('span');
            tag.classList.add('tag');
            tag.textContent = category;
            selectedCategoriesDiv.appendChild('tag');
        };

    });
});