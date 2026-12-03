import os
from django.core.exceptions import ValidationError

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

def validate_procedure_file(file):

    filename = os.path.basename(file.name).lower()
    extension = os.path.splitext(filename)[1]

    # 1. Permitir únicamente PDF
    if extension != ".pdf":
        raise ValidationError(
            f"Solo se permiten archivos PDF: {filename}"
        )

    # 2. Validar tamaño
    if file.size > MAX_FILE_SIZE:
        raise ValidationError(
            "El archivo supera el límite de 10 MB."
        )

    # 3. Validar contenido real del PDF
    header = file.read(5)
    file.seek(0)

    if not header.startswith(b"%PDF-"):
        raise ValidationError(
            "El contenido del archivo no corresponde a un PDF válido."
        )

    return True