import graphene

from graphene_django.types import DjangoObjectType

from staff.models import BadgeClassStaff, FacultyStaff, InstitutionStaff, IssuerStaff

STAFFTYPE_FIELDS = (
    "user",
    "may_create",
    "may_read",
    "may_update",
    "may_delete",
    "may_award",
    "may_sign",
    "may_administrate_users",
)


class InstitutionStaffType(DjangoObjectType):
    class Meta:
        model = InstitutionStaff
        fields = STAFFTYPE_FIELDS


class FacultyStaffType(DjangoObjectType):
    class Meta:
        model = FacultyStaff
        fields = STAFFTYPE_FIELDS


class IssuerStaffType(DjangoObjectType):
    class Meta:
        model = IssuerStaff
        fields = STAFFTYPE_FIELDS


class BadgeClassStaffType(DjangoObjectType):
    class Meta:
        model = BadgeClassStaff
        fields = STAFFTYPE_FIELDS


class PermissionType(graphene.ObjectType):
    may_create = graphene.Boolean()
    may_read = graphene.Boolean()
    may_update = graphene.Boolean()
    may_delete = graphene.Boolean()
    may_award = graphene.Boolean()
    may_sign = graphene.Boolean()
    may_administrate_users = graphene.Boolean()
