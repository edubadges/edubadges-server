from django.contrib.admin import ModelAdmin, TabularInline
from django.http import HttpResponseRedirect
from django.urls import reverse
from django_object_actions import DjangoObjectActions

from issuer.models import (
    BadgeClass,
    BadgeClassAlignment,
    BadgeClassExtension,
    BadgeInstance,
    BadgeInstanceExtension,
    Issuer,
    IssuerExtension,
)
from mainsite.admin import badgr_admin
from mainsite.utils import admin_list_linkify


class IssuerStaffInline(TabularInline):
    model = Issuer.staff.through
    extra = 0
    raw_id_fields = ("user",)


class IssuerExtensionInline(TabularInline):
    model = IssuerExtension
    extra = 0
    fields = ("name", "original_json")


class IssuerAdmin(DjangoObjectActions, ModelAdmin):
    readonly_fields = ("created_at", "created_by", "old_json", "source", "source_url", "entity_id", "archived")
    list_display = (
        "name_english",
        "name_dutch",
        "img",
        "entity_id",
        "created_by",
        "created_at",
        "archived",
        admin_list_linkify("faculty", "name_english"),
        admin_list_linkify("institution", "name_english"),
    )
    list_display_links = ("name_english",)
    list_filter = ("created_at",)
    search_fields = ("name_english", "name_dutch", "entity_id")
    fieldsets = (
        (
            "Metadata",
            {"fields": ("created_by", "created_at", "source", "source_url", "entity_id"), "classes": ("collapse",)},
        ),
        (
            None,
            {
                "fields": (
                    "image_dutch",
                    "image_english",
                    "name_english",
                    "url_english",
                    "name_dutch",
                    "url_dutch",
                    "email",
                    "description_english",
                    "description_dutch",
                    "badgrapp",
                    "archived",
                )
            },
        ),
        ("JSON", {"fields": ("old_json",)}),
        ("Faculties", {"fields": ("faculty",)}),
    )
    inlines = [IssuerStaffInline, IssuerExtensionInline]
    change_actions = ["redirect_badgeclasses"]

    def img(self, obj):
        try:
            return f'<img src="{obj.image.url}" width="32"/>'
        except ValueError:
            return obj.image

    img.short_description = "Image"
    img.allow_tags = True

    def redirect_badgeclasses(self, request, obj):
        return HttpResponseRedirect(reverse("admin:issuer_badgeclass_changelist") + f"?issuer__id={obj.id}")

    redirect_badgeclasses.label = "BadgeClasses"
    redirect_badgeclasses.short_description = "See this issuer's defined BadgeClasses"


badgr_admin.register(Issuer, IssuerAdmin)


class BadgeClassAlignmentInline(TabularInline):
    model = BadgeClassAlignment
    extra = 0
    fields = ("target_name", "target_url", "target_description", "target_framework", "target_code")


class BadgeClassExtensionInline(TabularInline):
    model = BadgeClassExtension
    extra = 0
    fields = ("name", "original_json")


class BadgeClassAdmin(DjangoObjectActions, ModelAdmin):
    readonly_fields = ("created_at", "created_by", "old_json", "source", "source_url", "entity_id")
    list_display = (
        "name",
        "badge_image",
        "entity_id",
        "archived",
        admin_list_linkify("issuer", "name_english"),
        admin_list_linkify("institution", "name_english"),
    )
    list_display_links = ("badge_image", "name")
    list_filter = ("created_at",)
    search_fields = ("name", "entity_id", "issuer__name_english")
    raw_id_fields = ("issuer",)
    fieldsets = (
        (
            "Metadata",
            {"fields": ("created_by", "created_at", "source", "source_url", "entity_id"), "classes": ("collapse",)},
        ),
        (None, {"fields": ("issuer", "image", "name", "description", "archived")}),
        ("Permissions", {"fields": ("award_allowed_institutions",)}),
        ("Criteria", {"fields": ("criteria_text",)}),
        ("JSON", {"fields": ("old_json",)}),
    )
    inlines = [
        BadgeClassAlignmentInline,
        BadgeClassExtensionInline,
    ]
    change_actions = ["redirect_issuer", "redirect_instances", "redirect_pathwaybadges"]

    def badge_image(self, obj):
        return f'<img src="{obj.image.url}" width="32"/>' if obj.image else ""

    badge_image.short_description = "Badge"
    badge_image.allow_tags = True

    def issuer_link(self, obj):
        return '<a href="{}">{}</a>'.format(
            reverse("admin:issuer_issuer_change", args=(obj.issuer.id,)), obj.issuer.name
        )

    issuer_link.allow_tags = True

    def redirect_instances(self, request, obj):
        return HttpResponseRedirect(reverse("admin:issuer_badgeinstance_changelist") + f"?badgeclass__id={obj.id}")

    redirect_instances.label = "Instances"
    redirect_instances.short_description = "See awarded instances of this BadgeClass"

    def redirect_issuer(self, request, obj):
        return HttpResponseRedirect(reverse("admin:issuer_issuer_change", args=(obj.issuer.id,)))

    redirect_issuer.label = "Issuer"
    redirect_issuer.short_description = "See this Issuer"

    def redirect_pathwaybadges(self, request, obj):
        return HttpResponseRedirect(
            reverse("admin:pathway_pathwayelementbadge_changelist") + f"?badgeclass__id={obj.id}"
        )

    redirect_pathwaybadges.label = "Pathway Badges"
    redirect_pathwaybadges.short_description = "Pathway Badges"


badgr_admin.register(BadgeClass, BadgeClassAdmin)


class BadgeInstanceExtensionInline(TabularInline):
    model = BadgeInstanceExtension
    extra = 0
    fields = ("name", "original_json")


class BadgeInstanceAdmin(DjangoObjectActions, ModelAdmin):
    readonly_fields = (
        "created_at",
        "created_by",
        "updated_at",
        "updated_by",
        "image",
        "entity_id",
        "old_json",
        "salt",
        "entity_id",
        "source",
        "source_url",
    )
    list_display = (
        "badge_image",
        "user",
        "entity_id",
        admin_list_linkify("badgeclass", "name"),
        admin_list_linkify("issuer", "name"),
        "award_type",
    )
    list_display_links = ("badge_image",)
    list_filter = ("created_at",)
    search_fields = ("recipient_identifier", "entity_id", "badgeclass__name", "issuer__name_english")
    raw_id_fields = ("badgeclass", "issuer")
    fieldsets = (
        (
            "Metadata",
            {
                "fields": (
                    "source",
                    "source_url",
                    "created_by",
                    "created_at",
                    "updated_by",
                    "updated_at",
                    "entity_id",
                    "salt",
                ),
                "classes": ("collapse",),
            },
        ),
        ("Badgeclass", {"fields": ("badgeclass", "issuer")}),
        (
            "Assertion",
            {
                "fields": (
                    "public",
                    "acceptance",
                    "recipient_type",
                    "recipient_identifier",
                    "image",
                    "issued_on",
                    "expires_at",
                )
            },
        ),
        ("Revocation", {"fields": ("revoked", "revocation_reason")}),
        ("JSON", {"fields": ("old_json",)}),
    )
    change_actions = ["redirect_issuer", "redirect_badgeclass"]
    inlines = [BadgeInstanceExtensionInline]

    def badge_image(self, obj):
        try:
            return f'<img src="{obj.image.url}" width="32"/>'
        except ValueError:
            return obj.image

    badge_image.short_description = "Badge"
    badge_image.allow_tags = True

    def has_add_permission(self, request):
        return False

    def redirect_badgeclass(self, request, obj):
        return HttpResponseRedirect(reverse("admin:issuer_badgeclass_change", args=(obj.badgeclass.id,)))

    redirect_badgeclass.label = "BadgeClass"
    redirect_badgeclass.short_description = "See this BadgeClass"

    def redirect_issuer(self, request, obj):
        return HttpResponseRedirect(reverse("admin:issuer_issuer_change", args=(obj.issuer.id,)))

    redirect_issuer.label = "Issuer"
    redirect_issuer.short_description = "See this Issuer"


badgr_admin.register(BadgeInstance, BadgeInstanceAdmin)


class BadgeclassExtensionAdmin(ModelAdmin):
    list_display = ("name", admin_list_linkify("badgeclass", "name"))
    search_fields = ("name", "original_json")


class IssuerExtensionAdmin(ModelAdmin):
    list_display = ("name", admin_list_linkify("issuer", "name"))
    search_fields = ("name", "original_json")


class BadgeInstanceExtensionAdmin(ModelAdmin):
    list_display = ("name", admin_list_linkify("badge_instance"))
    search_fields = ("name", "original_json")


badgr_admin.register(IssuerExtension, IssuerExtensionAdmin)
badgr_admin.register(BadgeClassExtension, BadgeclassExtensionAdmin)
badgr_admin.register(BadgeInstanceExtension, BadgeInstanceExtensionAdmin)
