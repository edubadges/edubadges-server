from django.contrib.admin import ModelAdmin, TabularInline
from django.contrib.auth.admin import UserAdmin
from django.contrib.contenttypes.models import ContentType
from django.forms import ModelForm
from django.urls import reverse
from django.utils.html import format_html

from badgeuser.models import (
    BadgeUser,
    CachedEmailAddress,
    EmailAddressVariant,
    StudentAffiliation,
    Terms,
    TermsAgreement,
    TermsUrl,
    UserProvisionment,
)
from mainsite.admin import badgr_admin
from mainsite.utils import admin_list_linkify
from staff.models import PermissionedRelationshipBase


class EmailAddressInline(TabularInline):
    model = CachedEmailAddress
    fk_name = "user"
    extra = 0
    fields = ("email", "verified", "primary")


class TermsAgreementInline(TabularInline):
    model = TermsAgreement
    fk_name = "user"
    can_delete = False
    extra = 0
    fields = ["agreed", "term_type", "institution", "admin_link"]
    readonly_fields = ["agreed", "term_type", "institution", "admin_link"]

    def has_add_permission(self, request, obj=None):
        return False

    def admin_link(self, obj):
        url = reverse("admin:badgeuser_terms_change", args=[obj.terms.id])
        return format_html('<a href="{}">View</a>', url)

    admin_link.short_description = "Details"

    def term_type(self, obj):
        return obj.terms.terms_type if obj.terms else "-"

    term_type.short_description = "Term Type"

    def institution(self, obj):
        return obj.terms.institution.name_english

    institution.short_description = "Institution"


class BadgeUserAdmin(UserAdmin):
    # Fields shown when editing an existing user
    fieldsets = (
        (None, {"fields": ("username", "password", "email", "first_name", "last_name", "is_teacher", "institution")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )

    # Fields shown when adding a new user
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("username", "password1", "password2", "email", "first_name", "last_name"),
            },
        ),
    )
    list_display = (
        "last_name",
        "first_name",
        "email",
        "eppn",
        "date_joined",
        admin_list_linkify("institution", "name"),
    )
    list_filter = ("is_active", "is_staff", "is_superuser", "date_joined", "last_login")
    search_fields = ("email", "first_name", "last_name", "username", "entity_id")
    filter_horizontal = ("groups", "user_permissions")
    inlines = [EmailAddressInline, TermsAgreementInline]
    autocomplete_fields = ("faculty",)

    def eppn(self, obj):
        student_affiliations = StudentAffiliation.objects.filter(user=obj)
        return ", ".join([s.eppn for s in student_affiliations]) if student_affiliations else None


badgr_admin.register(BadgeUser, BadgeUserAdmin)


class EmailAddressVariantAdmin(ModelAdmin):
    search_fields = ("canonical_email", "email")
    list_display = ("email", "canonical_email")
    raw_id_fields = ("canonical_email",)


badgr_admin.register(EmailAddressVariant, EmailAddressVariantAdmin)


class TermsInlineForm(ModelForm):
    class Meta:
        model = Terms
        fields = ("terms_type", "version", "entity_id")


class TermsInline(TabularInline):
    model = Terms
    extra = 0

    form = TermsInlineForm
    readonly_fields = ("entity_id",)


class TermsUrlInline(TabularInline):
    model = TermsUrl
    extra = 0


class TermsAdmin(ModelAdmin):
    list_display = ("terms_type", admin_list_linkify("institution", "name"), "version", "created_at", "terms_url_count")
    readonly_fields = ("created_at", "created_by", "updated_at", "updated_by", "entity_id")

    inlines = [TermsUrlInline]

    def terms_url_count(self, obj):
        return len(obj.terms_urls.all())


badgr_admin.register(Terms, TermsAdmin)


class TermsUrlAdmin(ModelAdmin):
    list_display = ("url", "language", admin_list_linkify("terms", "terms_type"))


badgr_admin.register(TermsUrl, TermsUrlAdmin)


class UserProvisionmentCreateForm(ModelForm):
    class Meta:
        model = UserProvisionment
        fields = ("email", "object_id", "content_type")


class UserProvisionmentAdmin(ModelAdmin):
    form = UserProvisionmentCreateForm
    list_display = ("created_at", "email", "type", "rejected")
    add_form_template = "admin/custom/userprovisionment_add_form.html"

    def save_model(self, request, obj, form, change):
        obj.created_by = request.user
        obj.data = PermissionedRelationshipBase.full_permissions()
        obj.for_teacher = True
        obj.type = obj.TYPE_FIRST_ADMIN_INVITATION
        obj.save()
        obj.send_email()

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        content_type = ContentType.objects.get(model="institution")
        form.base_fields["content_type"].initial = content_type.id
        form.base_fields["content_type"].disabled = True
        form.base_fields["content_type"].help_text = "This field is not editable"
        form.base_fields["object_id"].help_text = "Set the ID of the institution the invite is for"
        return form


badgr_admin.register(UserProvisionment, UserProvisionmentAdmin)
