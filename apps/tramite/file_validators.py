
import os
from django.core.exceptions import ValidationError

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

ALLOWED_EXTENSIONS = {
    ".pdf",
    ".jpg",
    ".jpeg",
    ".png",
}

def validate_procedure_file(file):

    filename = os.path.basename(file.name).lower()
    extension = os.path.splitext(filename)[1]

    # 1. Validar extensión
    if extension not in ALLOWED_EXTENSIONS:
        raise ValidationError(
            f"Archivo no permitido: {filename}"
        )

    # 2. Evitar extensiones dobles peligrosas
    dangerous_extensions = {
        ".php", ".phtml", ".phar",
        ".php3", ".php4", ".php5",
        ".php7", ".cgi", ".pl", ".py"
    }

    parts = filename.split(".")

    if any(
        f".{part}" in dangerous_extensions
        for part in parts[:-1]
    ):
        raise ValidationError(
            "El nombre del archivo contiene una extensión peligrosa."
        )

    # 3. Validar tamaño
    if file.size > MAX_FILE_SIZE:
        raise ValidationError(
            "El archivo supera el límite de 10 MB."
        )

    # 4. Validar contenido real
    header = file.read(16)
    file.seek(0)

    valid_signatures = {
        ".pdf": header.startswith(b"%PDF-"),
        ".png": header.startswith(b"\x89PNG\r\n\x1a\n"),
        ".jpg": header.startswith(b"\xff\xd8\xff"),
        ".jpeg": header.startswith(b"\xff\xd8\xff"),
    }

    if not valid_signatures.get(extension, False):
        raise ValidationError(
            "El contenido del archivo no corresponde a su extensión."
        )

    return True
