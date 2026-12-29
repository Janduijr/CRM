from django.core.exceptions import ValidationError


def validade_tamanho(value):
    if value.size > 7 * 1024 * 1024:
        raise ValidationError(
            "A foto tem tamanho máximo de 7 MB! Recebido: %(value)s MB",
            params={'value': f"{value.size / 1024 / 1024:.1f}"}
        )