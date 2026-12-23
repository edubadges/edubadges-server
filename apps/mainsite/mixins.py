from collections import OrderedDict
from itertools import chain

from rest_framework import serializers

from mainsite.utils import generate_image_url


class ImageUrlGetterMixin:
    """
    Model mixin to get image url
    """

    def image_url(self):
        return generate_image_url(self.image)


class DefaultLanguageMixin:
    """
    Model mixin to get default language
    """

    @property
    def default_language(self):
        return self.institution.default_language


class InternalValueErrorOverrideMixin:
    """
    Mixin used to override errors created when to_internal_value() Serializer method is called
    create your own to_internal_value_error_override() method to go along with this mixin.
    """

    def to_internal_value(self, data):
        errors = self.to_internal_value_error_override(data)
        if errors:
            try:
                super().to_internal_value(data)
                raise serializers.ValidationError(detail=errors)  # noqa: TRY301
            except serializers.ValidationError as e:
                e.detail = OrderedDict(chain(e.detail.items(), errors.items()))
                raise e  # noqa: TRY201
        else:
            return super().to_internal_value(data)
