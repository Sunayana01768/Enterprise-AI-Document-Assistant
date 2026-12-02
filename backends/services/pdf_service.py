import os

UPLOAD_DIRECTORY = "uploads"

os.makedirs(
    UPLOAD_DIRECTORY,
    exist_ok=True
)

def save_file(
        file_name: str,
        content: bytes
):

    file_path = os.path.join(
        UPLOAD_DIRECTORY,
        file_name
    )

    with open(
            file_path,
            "wb"
    ) as file:
        file.write(content)

    return file_path
