from mainsite.extensions_validators import BaseExtensionValidator
from rest_framework.exceptions import ValidationError


class ValidImageValidator:
    """
    Verify a value is file-like and is a PNG
    """

    def __call__(self, image):
        if image:

            def _raise(message: str):
                raise ValidationError(message)

            try:
                from PIL import Image  # noqa: PLC0415

                img = Image.open(image)
                img.verify()
                if img.format != "PNG":
                    _raise("Invalid PNG")
            except Exception:  # noqa: BLE001
                _raise("Invalid image.")


class ExtensionValidator:
    """
    Core validator that loops over extensions and delegates
    to the registered validators.
    """

    @staticmethod
    def validate(extension_input: dict):
        errors = []

        for ext_key, ext_value in extension_input.items():
            validator = BaseExtensionValidator.REGISTRY.get(ext_key)

            if not validator:
                errors.append(f"Unknown extension: {ext_key}")
                continue

            ext_errors = validator.validate(ext_value)
            errors.extend(f"{ext_key}: {err}" for err in ext_errors)

        return {
            "valid": len(errors) == 0,
            "messages": errors,
        }


class BadgeExtensionValidator:
    message = "Invalid OpenBadges Extension"

    def __init__(self):
        self.validator = ExtensionValidator()

    def __call__(self, value):
        if not value:
            return

        result = self.validator.validate(value.copy())

        if not result["valid"]:
            raise ValidationError(result["messages"] or self.message)
