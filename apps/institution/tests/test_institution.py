from institution.models import Institution
from institution.testfiles.helper import institution_json
from mainsite.exceptions import BadgrValidationFieldError
from mainsite.tests import BadgrTestCase


class InstitutionTest(BadgrTestCase):
    def setUp(self):
        super().setUp()
        self.faculty_data = {
            "name_english": "Faculty Name",
            "description_english": "Description English",
            "name_dutch": "Faculteit Naam",
            "description_dutch": "Beschrijving Nederlands",
        }

    def test_edit_institution(self):
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_read=True, may_create=True, may_update=True)
        description = "description"
        institution_json["description_english"] = description
        institution_json["description_dutch"] = description
        response = self.client.put(
            f"/institution/edit/{teacher1.institution.entity_id}",
            data=institution_json,
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)
        institution = Institution.objects.get(pk=teacher1.institution.pk)
        self.assertEqual(institution.description_english, description)
        response = self.client.delete(
            f"/institution/edit/{teacher1.institution.entity_id}", content_type="application/json"
        )
        self.assertEqual(response.status_code, 405)

    def test_check_institutions_validity(self):
        teacher1 = self.setup_teacher()
        teacher1.institution.identifier  # noqa: B018
        response = self.client.post(
            "/institution/check", data=[teacher1.institution.identifier], content_type="application/json"
        )
        self.assertTrue(response.data[0]["valid"])
        response = self.client.post("/institution/check", data=["NOT EXIST"], content_type="application/json")
        self.assertFalse(response.data[0]["valid"])

    def test_create_faculty(self):
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_create=True)
        response = self.client.post(
            "/institution/faculties/create", data=self.faculty_data, content_type="application/json"
        )
        self.assertEqual(response.status_code, 201)

    def test_may_update_faculty_same_institution(self):
        """A user with may_update on the institution can update a faculty."""
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_update=True)
        faculty = self.setup_faculty(institution=teacher1.institution)

        update_data = self.faculty_data
        update_data["name_english"] = "Updated Faculty Name"
        update_data["name_dutch"] = "Bijgewerkte Faculteit Naam"
        update_data["description_english"] = "Updated description"
        update_data["description_dutch"] = "Bijgewerkte beschrijving"

        response = self.client.put(
            f"/institution/faculties/edit/{faculty.entity_id}",
            data=update_data,
            content_type="application/json",
        )
        self.assertEqual(200, response.status_code)
        faculty.refresh_from_db()
        self.assertEqual(faculty.name_english, "Updated Faculty Name")
        self.assertEqual(faculty.institution.id, teacher1.institution.id)

    def test_may_not_move_faculty_to_other_institution(self):
        """A user cannot move a faculty to an institution at another institution."""
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_update=True)

        # Faculty at institution A
        faculty_a = self.setup_faculty(institution=teacher1.institution)

        # Institution B (different institution)
        institution_b = self.setup_institution()

        update_data = self.faculty_data
        update_data["institution"] = institution_b.entity_id

        response = self.client.put(
            f"/institution/faculties/edit/{faculty_a.entity_id}",
            data=update_data,
            content_type="application/json",
        )
        self.assertEqual(400, response.status_code)
        self.assertEqual(
            str(response.data["fields"]["error_message"]),
            "You are not allowed to update institution data of any faculty",
        )

    def test_faculty_delete(self):
        """Test recursive faculty deletion"""
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_delete=True)
        student = self.setup_student(affiliated_institutions=[teacher1.institution])
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        badgeclass = self.setup_badgeclass(issuer=issuer)
        assertion = self.setup_assertion(recipient=student, badgeclass=badgeclass, created_by=teacher1)
        response_fail = self.client.delete(
            f"/institution/faculties/delete/{faculty.entity_id}", content_type="application/json"
        )
        self.assertEqual(response_fail.status_code, 404)
        assertion.delete()
        response_success = self.client.delete(
            f"/institution/faculties/delete/{faculty.entity_id}", content_type="application/json"
        )
        self.assertEqual(response_success.status_code, 204)
        self.assertTrue(self.instance_is_removed(faculty))
        self.assertTrue(self.instance_is_removed(issuer))
        self.assertTrue(self.instance_is_removed(badgeclass))
        self.assertEqual(len(teacher1.institution.cached_faculties()), 0)


class InstitutionModelsTest(BadgrTestCase):
    def test_faculty_uniqueness_constraints_when_archiving(self):
        """Checks if uniquness constraints on name dont trigger for archived Faculties"""
        teacher1 = self.setup_teacher(authenticate=True)
        setup_faculty_kwargs = {"institution": teacher1.institution, "name_english": "The same"}
        faculty = self.setup_faculty(**setup_faculty_kwargs)
        self.assertRaises(BadgrValidationFieldError, self.setup_faculty, **setup_faculty_kwargs)
        setup_faculty_kwargs["archived"] = True
        self.setup_faculty(**setup_faculty_kwargs)
        faculty.archive()

    def test_institution_uniquenss_constraint(self):
        setup_institution_kwargs = {"name_english": "same"}
        self.setup_institution(**setup_institution_kwargs)
        self.assertRaises(BadgrValidationFieldError, self.setup_institution, **setup_institution_kwargs)


class TestInstitutionSchema(BadgrTestCase):
    def test_institution_schema(self):
        teacher1 = self.setup_teacher(authenticate=True)
        query = """
            query foo {
                institutions {
                    entityId
                    grondslagFormeel
                    grondslagInformeel
                    identifier
                    contentTypeId
                    defaultLanguage
                }
            }
        """
        self.setup_staff_membership(teacher1, teacher1.institution, may_read=True)
        response = self.graphene_post(teacher1, query)
        self.assertTrue(bool(response["data"]["institutions"][0]["contentTypeId"]))
        self.assertTrue(bool(response["data"]["institutions"][0]["entityId"]))
        self.assertTrue(bool(response["data"]["institutions"][0]["grondslagFormeel"]))
        self.assertTrue(bool(response["data"]["institutions"][0]["grondslagInformeel"]))
        self.assertTrue(bool(response["data"]["institutions"][0]["defaultLanguage"]))

    def test_faculty_schema(self):
        teacher1 = self.setup_teacher(authenticate=True)
        query = "query foo {faculties {entityId contentTypeId}}"
        self.setup_staff_membership(teacher1, teacher1.institution, may_read=True)
        self.setup_faculty(institution=teacher1.institution)
        response = self.graphene_post(teacher1, query)
        self.assertTrue(bool(response["data"]["faculties"][0]["contentTypeId"]))
        self.assertTrue(bool(response["data"]["faculties"][0]["entityId"]))
