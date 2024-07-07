document.getElementById('id_article_image').addEventListener('change', function(event){
    let file = event.target.files[0];
    let reader = new FileReader();

    reader.onload = function(e) {
        let previewImage = document.getElementsByClassName('arc__articleImg')[0];
        if (previewImage) {
            previewImage.src = e.target.result;
        } else {
            console.error('Imagen no encontrada');
        }
    };

    reader.readAsDataURL(file);
});