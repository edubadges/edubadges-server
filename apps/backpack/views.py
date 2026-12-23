from django.http import Http404
from django.views.generic import RedirectView

from issuer.models import BadgeInstance


class LegacyBadgeShareRedirectView(RedirectView):
    permanent = True

    def get_redirect_url(self, *args, **kwargs):
        entity_id = kwargs.get("entity_id")
        if not entity_id:
            raise Http404
        try:
            badgeinstance = BadgeInstance.objects.get(entity_id=entity_id)
        except BadgeInstance.DoesNotExist:
            raise Http404  # noqa: B904
        return badgeinstance.public_url
