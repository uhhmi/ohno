import os
from ohno_the_third.settings import MEDIA_URL

def articles_img_path(instance, filename):
    base_filename, file_extension = os.path.splitext(filename)
    upload_path =f'articles/{instance.author.pk}/{instance.title}/{base_filename}{file_extension}'
    return upload_path