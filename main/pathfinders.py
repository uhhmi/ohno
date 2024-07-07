import os

def users_profile_pic_path(instance, filename):
    base_filename, file_extension = os.path.splitext(filename)
    upload_path = f'{instance.id}/profile_pic/{base_filename}{file_extension}'
    return upload_path