import cloudinary.uploader
import cloudinary_config

def upload_resume(file_path):

    result = cloudinary.uploader.upload(
        file_path,
        resource_type="auto"
    )

    return result