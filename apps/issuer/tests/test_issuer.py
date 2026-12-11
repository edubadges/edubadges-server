import copy
import json
import os

from directaward.models import DirectAward
from django.db.models import ProtectedError
from django.urls import reverse
from institution.models import Institution
from institution.testfiles.helper import faculty_json
from issuer.models import BadgeClass, Issuer
from issuer.testfiles.helper import badgeclass_json, issuer_json
from lti_edu.models import StudentsEnrolled
from mainsite.exceptions import BadgrValidationError, BadgrValidationFieldError, BadgrValidationMultipleFieldError
from mainsite.tests import BadgrTestCase


class IssuerAPITest(BadgrTestCase):
    def test_assertion_revoking(self):
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_award=True)
        student = self.setup_student(affiliated_institutions=[teacher1.institution])
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        badgeclass = self.setup_badgeclass(issuer=issuer)
        assertion = self.setup_assertion(recipient=student, badgeclass=badgeclass, created_by=teacher1)
        post_data = {"revocation_reason": "revocation_reason", "assertions": [{"entity_id": assertion.entity_id}]}
        response = self.client.post("/issuer/revoke-assertions", json.dumps(post_data), content_type="application/json")
        self.assertEqual(response.status_code, 200)

    def test_create_issuer(self):
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_create=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer_json["faculty"] = faculty.entity_id
        response = self.client.post("/issuer/create", json.dumps(issuer_json), content_type="application/json")
        self.assertEqual(201, response.status_code)
        del issuer_json["image_english"]
        del issuer_json["image_dutch"]
        issuer_json["name_english"] = "other_name"
        issuer_json["name_dutch"] = "andere_naam"
        response = self.client.post("/issuer/create", json.dumps(issuer_json), content_type="application/json")
        created_no_image_issuer = Issuer.objects.get(entity_id=response.data["entity_id"])
        self.assertEqual(response.data["image_english"], created_no_image_issuer.institution.image_url())

    def test_may_not_create_issuer(self):
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_read=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer_json["faculty"] = faculty.entity_id
        response = self.client.post("/issuer/create", json.dumps(issuer_json), content_type="application/json")
        self.assertEqual(400, response.status_code)
        self.assertEqual(str(response.data["fields"]["error_message"]), "You don't have the necessary permissions")

    def test_may_not_move_issuer_to_other_institution(self):
        """A user cannot move an issuer to a faculty at another institution."""
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_update=True)

        # Issuer at institution A
        faculty_a = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty_a, created_by=teacher1)

        # Faculty at institution B (different institution)
        institution_b = self.setup_institution()
        faculty_b = self.setup_faculty(institution=institution_b)

        update_data = copy.deepcopy(issuer_json)
        update_data["faculty"] = faculty_b.entity_id

        response = self.client.put(
            f"/issuer/edit/{issuer.entity_id}", json.dumps(update_data), content_type="application/json"
        )
        self.assertEqual(400, response.status_code)
        self.assertEqual(
            str(response.data["fields"]["error_message"]),
            "You don't have the necessary permissions to move this issuer to the new faculty",
        )

    def test_may_update_issuer_same_institution(self):
        """A user with may_update on the institution can update an issuer without changing the faculty."""
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_update=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        update_data = {
            "name_english": "Updated Issuer Name",
            "name_dutch": "Bijgewerkte Uitgever Naam",
            "description_english": "Updated description",
            "description_dutch": "Bijgewerkte beschrijving",
            "url_english": "https://updated.example.com",
            "url_dutch": "https://bijgewerkt.example.nl",
            "email": "updated@testies.test",
            "faculty": faculty.entity_id,
        }
        response = self.client.put(
            f"/issuer/edit/{issuer.entity_id}", json.dumps(update_data), content_type="application/json"
        )
        self.assertEqual(200, response.status_code)
        issuer.refresh_from_db()
        self.assertEqual(issuer.name_english, "Updated Issuer Name")
        self.assertEqual(issuer.faculty.id, faculty.id)

    def test_may_update_faculty_same_institution(self):
        """A user with may_update on the institution can update a faculty without changing the institution."""
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_update=True)
        faculty = self.setup_faculty(institution=teacher1.institution)

        update_data = copy.deepcopy(faculty_json)
        update_data["name_english"] = "Updated Faculty Name"
        update_data["name_dutch"] = "Bijgewerkte Faculteit Naam"
        update_data["description_english"] = "Updated description"
        update_data["description_dutch"] = "Bijgewerkte beschrijving"

        response = self.client.put(
            f"/institution/faculties/edit/{faculty.entity_id}",
            json.dumps(update_data),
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

        update_data = copy.deepcopy(faculty_json)
        update_data["institution"] = institution_b.entity_id

        response = self.client.put(
            f"/institution/faculties/edit/{faculty_a.entity_id}",
            json.dumps(update_data),
            content_type="application/json",
        )
        self.assertEqual(400, response.status_code)
        self.assertEqual(
            str(response.data["fields"]["error_message"]),
            "You don't have the necessary permissions to move this faculty to the new institution",
        )

    def test_may_update_badgeclass_same_issuer(self):
        """A user with may_update on the issuer can update a badgeclass without changing the issuer."""
        teacher1 = self.setup_teacher(authenticate=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        self.setup_staff_membership(teacher1, issuer, may_update=True)
        badgeclass = self.setup_badgeclass(issuer=issuer)

        update_data = copy.deepcopy(badgeclass_json)
        update_data["issuer"] = issuer.entity_id
        update_data["badge_class_type"] = BadgeClass.BADGE_CLASS_TYPE_REGULAR
        update_data["name"] = "Updated Badgeclass Name"
        update_data["description"] = "Updated description"

        response = self.client.put(
            f"/issuer/badgeclasses/edit/{badgeclass.entity_id}",
            json.dumps(update_data),
            content_type="application/json",
        )
        self.assertEqual(200, response.status_code)
        badgeclass.refresh_from_db()
        self.assertEqual(badgeclass.name, "Updated Badgeclass Name")
        self.assertEqual(badgeclass.issuer.id, issuer.id)

    def test_may_not_move_badgeclass_to_other_issuer(self):
        """A user cannot move a badgeclass to an issuer at another institution (fix for Bevinding 2a)."""
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_update=True)

        # Issuer at institution A
        faculty_a = self.setup_faculty(institution=teacher1.institution)
        issuer_a = self.setup_issuer(faculty=faculty_a, created_by=teacher1)
        badgeclass = self.setup_badgeclass(issuer=issuer_a)

        # Issuer at institution B (different institution)
        institution_b = self.setup_institution()
        faculty_b = self.setup_faculty(institution=institution_b)
        issuer_b = self.setup_issuer(faculty=faculty_b, created_by=teacher1)

        update_data = copy.deepcopy(badgeclass_json)
        update_data["issuer"] = issuer_b.entity_id
        update_data["badge_class_type"] = BadgeClass.BADGE_CLASS_TYPE_REGULAR

        response = self.client.put(
            f"/issuer/badgeclasses/edit/{badgeclass.entity_id}",
            json.dumps(update_data),
            content_type="application/json",
        )
        self.assertEqual(400, response.status_code)
        self.assertEqual(
            str(response.data["fields"]["error_message"]),
            "You don't have the necessary permissions to move this badgeclass to the new issuer",
        )


class IssuerPublicAPITest(BadgrTestCase):
    def test_create_badgeclass(self):
        teacher1 = self.setup_teacher(authenticate=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        self.setup_staff_membership(teacher1, issuer, may_create=True)
        badgeclass_json_copy = copy.deepcopy(badgeclass_json)
        badgeclass_json_copy["issuer"] = issuer.entity_id
        badgeclass_json_copy["badge_class_type"] = BadgeClass.BADGE_CLASS_TYPE_REGULAR
        response = self.client.post(
            "/issuer/badgeclasses/create", json.dumps(badgeclass_json_copy), content_type="application/json"
        )
        self.assertEqual(201, response.status_code)

    def test_create_badgeclass_alignments(self):
        teacher1 = self.setup_teacher(authenticate=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        self.setup_staff_membership(teacher1, issuer, may_create=True)
        badgeclass_json_copy = copy.deepcopy(badgeclass_json)
        badgeclass_json_copy["issuer"] = issuer.entity_id
        badgeclass_json_copy["badge_class_type"] = BadgeClass.BADGE_CLASS_TYPE_REGULAR
        alignment_json = [
            {
                "target_name": "name",
                "target_url": "http://www.google.com",
                "target_description": "descr",
                "target_framework": "framework",
                "target_code": "code",
            }
        ]
        badgeclass_json_copy["alignments"] = alignment_json
        response = self.client.post(
            "/issuer/badgeclasses/create", json.dumps(badgeclass_json_copy), content_type="application/json"
        )
        self.assertEqual(201, response.status_code)

    def test_create_badgeclass_grondslag_failure(self):
        teacher1 = self.setup_teacher(authenticate=True)
        teacher1.institution.grondslag_formeel = None
        teacher1.institution.save()
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        self.setup_staff_membership(teacher1, issuer, may_create=True)
        badgeclass_json_copy = copy.deepcopy(badgeclass_json)
        badgeclass_json_copy["formal"] = True
        badgeclass_json_copy["issuer"] = issuer.entity_id
        badgeclass_json_copy["badge_class_type"] = BadgeClass.BADGE_CLASS_TYPE_REGULAR
        response = self.client.post(
            "/issuer/badgeclasses/create", json.dumps(badgeclass_json_copy), content_type="application/json"
        )
        self.assertEqual("215", str(response.data["fields"]["error_code"]))
        badgeclass_json_copy["formal"] = False
        response = self.client.post(
            "/issuer/badgeclasses/create", json.dumps(badgeclass_json_copy), content_type="application/json"
        )
        self.assertEqual(201, response.status_code)
        teacher1.institution.grondslag_formeel = Institution.GRONDSLAG_GERECHTVAARDIGD_BELANG
        teacher1.institution.grondslag_informeel = None
        teacher1.institution.save()
        response = self.client.post(
            "/issuer/badgeclasses/create", json.dumps(badgeclass_json_copy), content_type="application/json"
        )
        self.assertEqual("216", str(response.data["fields"]["error_code"]))
        badgeclass_json_copy["formal"] = True
        badgeclass_json_copy["name"] = "And now for something completely different"
        response = self.client.post(
            "/issuer/badgeclasses/create", json.dumps(badgeclass_json_copy), content_type="application/json"
        )
        self.assertEqual(201, response.status_code)

    def test_create_badgeclass_image_too_large(self):
        teacher1 = self.setup_teacher(authenticate=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        self.setup_staff_membership(teacher1, issuer, may_create=True)
        badgeclass_json_copy = copy.deepcopy(badgeclass_json)
        badgeclass_json_copy["issuer"] = issuer.entity_id
        image_path = self.get_test_image_path_too_large()
        image_base64 = self.get_image_data(image_path)
        badgeclass_json_copy["image"] = image_base64
        response = self.client.post(
            "/issuer/badgeclasses/create", json.dumps(badgeclass_json_copy), content_type="application/json"
        )
        self.assertEqual(400, response.status_code)
        self.assertTrue(bool(str(response.data["fields"]["error_message"]["image"][0]["error_message"])))

    def test_may_not_create_badgeclass(self):
        teacher1 = self.setup_teacher(authenticate=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        self.setup_staff_membership(teacher1, issuer, may_read=True)
        badgeclass_json_copy = copy.deepcopy(badgeclass_json)
        badgeclass_json_copy["issuer"] = issuer.entity_id
        badgeclass_json_copy["badge_class_type"] = BadgeClass.BADGE_CLASS_TYPE_REGULAR
        response = self.client.post(
            "/issuer/badgeclasses/create", json.dumps(badgeclass_json_copy), content_type="application/json"
        )
        self.assertEqual(400, response.status_code)
        self.assertEqual(str(response.data["fields"]["error_message"]), "You don't have the necessary permissions")

    def test_archive_entity(self):
        """Test archiving of Issuer and Badgeclasses and it's failures"""
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_delete=True)
        student = self.setup_student(affiliated_institutions=[teacher1.institution])
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        badgeclass = self.setup_badgeclass(issuer=issuer)
        assertion = self.setup_assertion(recipient=student, badgeclass=badgeclass, created_by=teacher1)
        # cannot archive when unrevoked assertion present
        badgeclass_response = self.client.delete(
            f"/issuer/badgeclasses/delete/{badgeclass.entity_id}", content_type="application/json"
        )
        self.assertEqual(badgeclass_response.status_code, 404)
        issuer_response = self.client.delete(f"/issuer/delete/{issuer.entity_id}", content_type="application/json")
        self.assertEqual(issuer_response.status_code, 404)
        assertion.revoke("For test reasons", student)
        # after revoking it should work
        issuer_response = self.client.delete(f"/issuer/delete/{issuer.entity_id}", content_type="application/json")
        self.assertEqual(issuer_response.status_code, 204)
        # and its child badgeclass is still gettable, even though it has been archived
        query = 'query foo{badgeClass(id: "' + badgeclass.entity_id + '") { entityId name } }'
        response = self.graphene_post(teacher1, query)
        badgeclass_data = response["data"]["badgeClass"]

        self.assertIsNotNone(badgeclass_data)
        self.assertEqual(badgeclass_data["entityId"], badgeclass.entity_id)
        self.assertEqual(badgeclass_data["name"], badgeclass.name)

        self.assertTrue(self.reload_from_db(issuer).archived)
        self.assertTrue(self.reload_from_db(badgeclass).archived)

    def test_cannot_delete_when_there_are_assertions(self):
        teacher1 = self.setup_teacher(authenticate=True)
        student = self.setup_student(affiliated_institutions=[teacher1.institution])
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        badgeclass = self.setup_badgeclass(issuer=issuer)
        assertion = self.setup_assertion(recipient=student, badgeclass=badgeclass, created_by=teacher1)  # noqa: F841
        response = self.client.delete(
            f"/issuer/badgeclasses/delete/{badgeclass.entity_id}", content_type="application/json"
        )
        self.assertEqual(response.status_code, 404)
        response = self.client.delete(f"/issuer/delete/{issuer.entity_id}", content_type="application/json")
        self.assertEqual(response.status_code, 404)

    def test_delete(self):
        teacher1 = self.setup_teacher(authenticate=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        badgeclass = self.setup_badgeclass(issuer=issuer)
        self.setup_staff_membership(teacher1, teacher1.institution, may_delete=True)
        badgeclass_response = self.client.delete(
            f"/issuer/badgeclasses/delete/{badgeclass.entity_id}", content_type="application/json"
        )
        self.assertEqual(badgeclass_response.status_code, 204)
        issuer_response = self.client.delete(f"/issuer/delete/{issuer.entity_id}", content_type="application/json")
        self.assertEqual(issuer_response.status_code, 204)
        self.assertTrue(self.instance_is_removed(badgeclass))
        self.assertTrue(self.instance_is_removed(issuer))
        self.assertEqual(faculty.cached_issuers().__len__(), 0)

    def test_enroll_and_award_badge(self):
        teacher1 = self.setup_teacher()
        student = self.setup_student(authenticate=True, affiliated_institutions=[teacher1.institution])
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        badgeclass = self.setup_badgeclass(issuer=issuer)
        direct_award = self.setup_direct_award(
            badgeclass=badgeclass, eppn=student.eppns[0]
        )  # setup direct award, to check if it will be removed after awarding
        self.setup_staff_membership(teacher1, teacher1.institution, may_award=True, may_read=True)
        enroll_body = {"badgeclass_slug": badgeclass.entity_id}
        terms = badgeclass._get_terms()
        accept_terms_body = [{"terms_entity_id": terms.entity_id, "accepted": True}]
        terms_accept_response = self.client.post(  # noqa: F841
            "/user/terms/accept", json.dumps(accept_terms_body), content_type="application/json"
        )
        enrollment_response = self.client.post(
            "/lti_edu/enroll", json.dumps(enroll_body), content_type="application/json"
        )
        self.assertEqual(enrollment_response.status_code, 201)
        self.client.logout()
        self.authenticate(teacher1)
        award_body = {
            "issue_signed": False,
            "create_notification": True,
            "enrollments": [
                {
                    "enrollment_entity_id": enrollment_response.data["entity_id"],
                    "evidence_items": [
                        {
                            "evidence_url": "invalid.com",
                            "narrative": "Some evidence narrative",
                            "name": "Some name",
                            "description": "Some description",
                        }
                    ],
                    "narrative": "Some assertion narrative",
                }
            ],
        }
        failure_response = self.client.post(
            f"/issuer/badgeclasses/award-enrollments/{badgeclass.entity_id}",
            json.dumps(award_body),
            content_type="application/json",
        )
        self.assertEqual(failure_response.status_code, 400)
        self.assertEqual(str(failure_response.data[0]["evidence_items"][0]["evidence_url"][0]), "Enter a valid URL.")
        award_body["enrollments"][0]["evidence_items"][0]["evidence_url"] = "https://www.valid.com"
        award_response = self.client.post(
            f"/issuer/badgeclasses/award-enrollments/{badgeclass.entity_id}",
            json.dumps(award_body),
            content_type="application/json",
        )
        assertion = student.cached_badgeinstances().first()
        evidence = assertion.cached_evidence().first()  # test cache update
        self.assertEqual(evidence.evidence_url, "https://www.valid.com")
        self.assertEqual(evidence.narrative, "Some evidence narrative")
        self.assertEqual(evidence.name, "Some name")
        self.assertEqual(evidence.description, "Some description")
        self.assertEqual(assertion.narrative, "Some assertion narrative")
        self.assertEqual(len(badgeclass.cached_assertions()), 1)  # test cache update
        self.assertEqual(award_response.status_code, 201)
        self.assertFalse(DirectAward.objects.filter(pk=direct_award.pk).exists())

    def test_enrollment_denial(self):
        teacher1 = self.setup_teacher(authenticate=True)
        student = self.setup_student(affiliated_institutions=[teacher1.institution])
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        badgeclass = self.setup_badgeclass(issuer=issuer)
        self.setup_staff_membership(
            teacher1, teacher1.institution, may_award=True, may_read=True, may_create=True, may_update=True
        )
        enrollment = StudentsEnrolled.objects.create(user=student, badge_class=badgeclass)
        response = self.client.put(
            reverse("api_lti_edu_update_enrollment", kwargs={"entity_id": enrollment.entity_id}),
            data=json.dumps({"denyReason": "Not eligible"}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)

    def test_award_badge_expiration_date(self):
        pass

    def test_assertion_image_privacy(self):
        teacher1 = self.setup_teacher()
        outside_teacher = self.setup_teacher()
        student = self.setup_student()
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        badgeclass = self.setup_badgeclass(issuer=issuer)
        assertion = self.setup_assertion(student, badgeclass, teacher1)
        response = self.client.get(f"/media/uploads/badges/{os.path.basename(assertion.image.path)}")
        self.assertEqual(response.status_code, 403)
        self.authenticate(outside_teacher)
        response = self.client.get(f"/media/uploads/badges/{os.path.basename(assertion.image.path)}")
        self.assertEqual(response.status_code, 403)
        self.authenticate(teacher1)
        response = self.client.get(f"/media/uploads/badges/{os.path.basename(assertion.image.path)}")
        self.assertEqual(response.status_code, 200)  # teacher belongs to assertion institution
        self.setup_staff_membership(teacher1, teacher1.institution, may_read=True)
        response = self.client.get(f"/media/uploads/badges/{os.path.basename(assertion.image.path)}")
        self.assertEqual(response.status_code, 200)
        assertion.public = True
        assertion.save()
        self.client.logout()
        response = self.client.get(f"/media/uploads/badges/{os.path.basename(assertion.image.path)}")
        self.assertEqual(response.status_code, 200)


class IssuerPublicAPITest(BadgrTestCase):
    def test_get_name_from_recipient_identifer(self):
        teacher1 = self.setup_teacher()
        student = self.setup_student()
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(teacher1, faculty=faculty)
        badgeclas = self.setup_badgeclass(issuer)
        assertion = self.setup_assertion(student, badgeclas, teacher1)
        eduid_hash = assertion.get_json()["recipient"]["identity"]
        salt = assertion.get_json()["recipient"]["salt"]
        response = self.client.get(f"/public/assertions/identity/{eduid_hash}/{salt}")
        self.assertEqual(response.status_code, 404)
        assertion.public = True
        assertion.save()
        response = self.client.get(f"/public/assertions/identity/{eduid_hash}/{salt}")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["validated_name"], assertion.get_validated_name())


# class IssuerExtensionsTest(BadgrTestCase):
#
#     TODO: this test cannot run, because you cannot verify extensions as their @context is hosted on the same machine  # noqa: E501, FIX002, TD002, TD003
#     def test_create_edit_remove_issuer_extensions(self):
#         teacher1 = self.setup_teacher(authenticate=True)
#         self.setup_staff_membership(teacher1, teacher1.institution, may_create=True, may_read=True, may_update=True)  # noqa: E501
#         faculty = self.setup_faculty(institution=teacher1.institution)
#         issuer_json['faculty'] = faculty.entity_id
#         response = self.client.post('/issuer/create', json.dumps(issuer_json), content_type='application/json')  # noqa: E501
#         issuer = Issuer.objects.get(entity_id=response.data['entity_id'])
#         self.assertEqual(issuer.extension_items.__len__(), 1)
#         extensions = issuer_json.pop('extensions')
#         issuer_json['extensions'] = {}
#         response = self.client.put('/issuer/edit/{}'.format(issuer.entity_id), json.dumps(issuer_json), content_type='application/json')  # noqa: E501
#         self.assertEqual(issuer.extension_items.__len__(), 0)
#         issuer_json['extensions'] = extensions
#         response = self.client.put('/issuer/edit/{}'.format(issuer.entity_id), json.dumps(issuer_json), content_type='application/json')  # noqa: E501
#         self.assertEqual(issuer.extension_items.__len__(), 1)
#
#     TODO: this test cannot run, because you cannot verify extensions as their @context is hosted on the same machine  # noqa: E501, FIX002, TD002, TD003
#     def test_create_edit_remove_badgeclass_extensions(self):
#         teacher1 = self.setup_teacher(authenticate=True)
#         self.setup_staff_membership(teacher1, teacher1.institution, may_create=True, may_read=True, may_update=True)  # noqa: E501
#         faculty = self.setup_faculty(institution=teacher1.institution)
#         issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
#         badgeclass_json['issuer'] = issuer.entity_id
#         response = self.client.post('/issuer/badgeclasses/create', json.dumps(badgeclass_json), content_type='application/json')  # noqa: E501
#         badgeclass = BadgeClass.objects.get(entity_id=response.data['entity_id'])
#         self.assertEqual(badgeclass.extension_items.__len__(), 2)
#         ects_extension = badgeclass_json['extensions'].pop('extensions:ECTSExtension')
#         response = self.client.put('/issuer/badgeclasses/edit/{}'.format(badgeclass.entity_id), json.dumps(badgeclass_json), content_type='application/json')  # noqa: E501
#         self.assertEqual(badgeclass.extension_items.__len__(), 1)
#         badgeclass_json['extensions']['extensions:ECTSExtension'] = ects_extension
#         response = self.client.put('/issuer/badgeclasses/edit/{}'.format(badgeclass.entity_id), json.dumps(badgeclass_json), content_type='application/json')  # noqa: E501
#         self.assertEqual(badgeclass.extension_items.__len__(), 2)
#
#     def test_institution_vars_end_up_in_issuer_json_as_extensions(self):
#         pass


class IssuerModelsTest(BadgrTestCase):
    def test_issuer_uniqueness_constraint(self):
        """Checks if uniquness constraints on name trigger for Issuers"""
        teacher1 = self.setup_teacher(authenticate=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        setup_issuer_kwargs = {"created_by": teacher1, "faculty": faculty, "name_english": "EN", "name_dutch": "NL"}
        issuer = self.setup_issuer(**setup_issuer_kwargs)  # noqa: F841
        self.assertRaises(BadgrValidationMultipleFieldError, self.setup_issuer, **setup_issuer_kwargs)
        del setup_issuer_kwargs["name_english"]
        self.assertRaises(BadgrValidationFieldError, self.setup_issuer, **setup_issuer_kwargs)

    def test_issuer_uniqueness_constraints_when_archiving(self):
        """Checks if uniquness constraints on name dont trigger for archived Issuers"""
        teacher1 = self.setup_teacher(authenticate=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        setup_issuer_kwargs = {"created_by": teacher1, "faculty": faculty, "name_english": "The same"}
        issuer = self.setup_issuer(**setup_issuer_kwargs)
        self.assertRaises(BadgrValidationFieldError, self.setup_issuer, **setup_issuer_kwargs)
        setup_issuer_kwargs["archived"] = True
        self.setup_issuer(**setup_issuer_kwargs)
        issuer.archive()

    def test_badgeclass_uniqueness_constraints_when_archiving(self):
        """Checks if uniquness constraints on name dont trigger for archived Badgeclasses"""
        teacher1 = self.setup_teacher(authenticate=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(created_by=teacher1, faculty=faculty)
        setup_badgeclass_kwargs = {"created_by": teacher1, "issuer": issuer, "name": "The same"}
        badgeclass = self.setup_badgeclass(**setup_badgeclass_kwargs)
        # setting up another badgeclass with same name and other kwargs should be possible
        self.setup_badgeclass(**setup_badgeclass_kwargs)
        # setting up another badgeclass with same kwargs but archived should also be possible
        setup_badgeclass_kwargs["archived"] = True
        self.setup_badgeclass(**setup_badgeclass_kwargs)
        badgeclass.archive()

    def test_recursive_deletion(self):
        """tests removal of entities and subsequent cache updates"""
        teacher1 = self.setup_teacher(authenticate=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        badgeclass = self.setup_badgeclass(issuer=issuer)
        staff = self.setup_staff_membership(teacher1, badgeclass)
        self.assertEqual(teacher1.cached_badgeclass_staffs(), [staff])
        issuer.delete()
        self.assertTrue(self.instance_is_removed(issuer))
        self.assertTrue(self.instance_is_removed(badgeclass))
        self.assertTrue(self.instance_is_removed(staff))
        self.assertEqual(teacher1.cached_badgeclass_staffs().__len__(), 0)
        self.assertEqual(faculty.cached_issuers().__len__(), 0)

    def test_recursive_archiving(self):
        """test archiving from Faculty down to Badgeclass and the uniqueness constraints on name that go with it"""
        teacher1 = self.setup_teacher(authenticate=True)
        student = self.setup_student(affiliated_institutions=[teacher1.institution])
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        badgeclass = self.setup_badgeclass(issuer=issuer)
        self.setup_assertion(student, badgeclass, teacher1, revoked=True)
        staff = self.setup_staff_membership(teacher1, badgeclass)
        self.assertEqual(teacher1.cached_badgeclass_staffs(), [staff])
        self.assertRaises(ProtectedError, teacher1.institution.delete)
        self.assertRaises(ProtectedError, faculty.delete)
        self.assertRaises(ProtectedError, issuer.delete)
        self.assertRaises(ProtectedError, badgeclass.delete)
        faculty.archive()
        self.assertTrue(self.reload_from_db(faculty).archived)
        self.assertTrue(self.reload_from_db(issuer).archived)
        self.assertTrue(self.reload_from_db(badgeclass).archived)
        self.assertTrue(self.instance_is_removed(staff))
        self.assertEqual(teacher1.cached_badgeclass_staffs().__len__(), 0)
        self.assertEqual(faculty.cached_issuers().__len__(), 1)
        self.assertEqual(issuer.cached_badgeclasses().__len__(), 1)
        self.assertEqual(teacher1.institution.cached_faculties().__len__(), 1)

    def test_badgeinstance_get_json(self):
        teacher1 = self.setup_teacher()
        student = self.setup_student(affiliated_institutions=[teacher1.institution])
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher1)
        badgeclass = self.setup_badgeclass(issuer=issuer)
        evidence_items = [{"evidence_url": "http://valid.com", "narrative": "Some narrative"}]
        assertion = self.setup_assertion(
            student, badgeclass, teacher1, evidence=evidence_items, narrative="assertion narrative"
        )
        assertion_data = assertion.get_json()
        self.assertEqual(assertion_data["evidence"][0]["id"], "http://valid.com")
        self.assertEqual(assertion_data["narrative"], "assertion narrative")

    def test_direct_award_sets_recipient_name_on_badgeinstance(self):
        teacher = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(
            teacher, teacher.institution, may_award=True, may_read=True, may_create=True, may_update=True
        )
        faculty = self.setup_faculty(institution=teacher.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher)
        badgeclass = self.setup_badgeclass(issuer=issuer)

        # Create a direct award with first and surname filled
        bundle = self.setup_direct_award_bundle(badgeclass=badgeclass, created_by=teacher, identifier_type="email")
        direct_award = self.setup_direct_award(
            badgeclass=badgeclass,
            bundle=bundle,
            recipient_email="student@example.com",
            recipient_first_name="John",
            recipient_surname="Doe",
        )

        # Create a student without validated_name so fallback name is used
        student = self.setup_student(email="student@example.com")
        student.validated_name = None
        student.save()

        # Award the direct award
        assertion = direct_award.award(student)

        self.assertEqual(assertion.recipient_name, "John Doe")

    def test_direct_award_with_incorrect_eppn_fails(self):
        teacher = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(
            teacher, teacher.institution, may_award=True, may_read=True, may_create=True, may_update=True
        )
        faculty = self.setup_faculty(institution=teacher.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher)
        badgeclass = self.setup_badgeclass(issuer=issuer)
        eppn_bundle = self.setup_direct_award_bundle(badgeclass=badgeclass, created_by=teacher, identifier_type="eppn")
        eppn_direct_award = self.setup_direct_award(
            badgeclass=badgeclass,
            bundle=eppn_bundle,
            recipient_email="student@example.com",
            recipient_first_name="John",
            recipient_surname="Doe",
            eppn="some-other-eppn",
        )

        student = self.setup_student(email="student@example.com")
        student.validated_name = None
        student.save()

        with self.assertRaises(BadgrValidationError):
            eppn_direct_award.award(student)

    def _create_badge_and_student(
        self,
        self_enrollment_disabled=False,  # noqa: FBT002
        formal=False,  # noqa: FBT002
        same_institution=False,  # noqa: FBT002
        schac_home_match_in_allowed_institutions=False,  # noqa: FBT002
    ):
        """Helper to create a badgeclass and test users"""
        teacher = self.setup_teacher()
        faculty = self.setup_faculty(institution=teacher.institution)
        issuer = self.setup_issuer(faculty=faculty, created_by=teacher)

        other_institution = self.setup_institution()
        badgeclass = self.setup_badgeclass(
            issuer=issuer,
            self_enrollment_disabled=self_enrollment_disabled,
            formal=formal,
        )

        if same_institution:
            student = self.setup_student(affiliated_institutions=[teacher.institution])
        else:
            student = self.setup_student(affiliated_institutions=[other_institution])

        if not same_institution and schac_home_match_in_allowed_institutions:
            badgeclass.award_allowed_institutions.add(other_institution)
            badgeclass.save()

        return badgeclass, student

    def test_enrollment_disabled_blocks_all_enrollments(self):
        test_cases = [
            (True, True, True),
            (True, True, False),
            (True, False, True),
            (True, False, False),
            (False, True, True),
            (False, True, False),
            (False, False, True),
            (False, False, False),
        ]

        for formal, same_institution, schac_home_match_in_allowed_institutions in test_cases:
            badgeclass, student = self._create_badge_and_student(
                self_enrollment_disabled=True,
                formal=formal,
                same_institution=same_institution,
                schac_home_match_in_allowed_institutions=schac_home_match_in_allowed_institutions,
            )
            self.assertFalse(badgeclass.user_may_enroll(student))

    def test_enrollment_allowed_for_formal_on_same_institution(self):
        # Not allowed when not same institution
        badgeclass, student = self._create_badge_and_student(
            self_enrollment_disabled=False, formal=True, same_institution=False
        )
        self.assertFalse(badgeclass.user_may_enroll(student))

        # Allowed when same institution
        badgeclass, student = self._create_badge_and_student(
            self_enrollment_disabled=False, formal=True, same_institution=True
        )
        self.assertTrue(badgeclass.user_may_enroll(student))

        # Having a match of schac home in allowed institutions should not make a difference for formal badges
        badgeclass, student = self._create_badge_and_student(
            self_enrollment_disabled=False,
            formal=True,
            same_institution=False,
            schac_home_match_in_allowed_institutions=True,
        )
        self.assertFalse(badgeclass.user_may_enroll(student))

        badgeclass, student = self._create_badge_and_student(
            self_enrollment_disabled=False,
            formal=True,
            same_institution=True,
            schac_home_match_in_allowed_institutions=True,
        )
        self.assertTrue(badgeclass.user_may_enroll(student))

    def test_enrollment_allowed_for_informal_when_schac_home_matches(self):
        # Not allowed when not same institution and no schac home match
        badgeclass, student = self._create_badge_and_student(
            self_enrollment_disabled=False,
            formal=False,
            same_institution=False,
            schac_home_match_in_allowed_institutions=False,
        )
        self.assertFalse(badgeclass.user_may_enroll(student))

        # Allowed when same institution
        badgeclass, student = self._create_badge_and_student(
            self_enrollment_disabled=False,
            formal=False,
            same_institution=True,
            schac_home_match_in_allowed_institutions=False,
        )
        self.assertTrue(badgeclass.user_may_enroll(student))

        # Allowed when not same institution but with schac home match
        badgeclass, student = self._create_badge_and_student(
            self_enrollment_disabled=False,
            formal=False,
            same_institution=False,
            schac_home_match_in_allowed_institutions=True,
        )
        self.assertTrue(badgeclass.user_may_enroll(student))


class IssuerSchemaTest(BadgrTestCase):
    def test_issuer_schema(self):
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_read=True, may_update=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        self.setup_issuer(teacher1, faculty=faculty)
        query = "query foo {issuers {entityId contentTypeId}}"
        response = self.graphene_post(teacher1, query)
        self.assertTrue(bool(response["data"]["issuers"][0]["contentTypeId"]))
        self.assertTrue(bool(response["data"]["issuers"][0]["entityId"]))

    def test_badgeclass_schema(self):
        teacher1 = self.setup_teacher(authenticate=True)
        self.setup_staff_membership(teacher1, teacher1.institution, may_read=True, may_award=True)
        faculty = self.setup_faculty(institution=teacher1.institution)
        issuer = self.setup_issuer(teacher1, faculty=faculty)
        badgeclass = self.setup_badgeclass(issuer)
        self.setup_direct_award(badgeclass)
        query = "query foo {badgeClasses {entityId contentTypeId directAwards {entityId badgeclass {entityId} } terms {entityId termsUrl {url excerpt language}}}}"  # noqa: E501
        response = self.graphene_post(teacher1, query)
        self.assertTrue(bool(response["data"]["badgeClasses"][0]["contentTypeId"]))
        self.assertTrue(bool(response["data"]["badgeClasses"][0]["entityId"]))
        self.assertTrue(bool(response["data"]["badgeClasses"][0]["directAwards"]))
        self.assertTrue(bool(response["data"]["badgeClasses"][0]["terms"]["termsUrl"][0]["language"]))
        self.assertEqual(len(response["data"]["badgeClasses"][0]["terms"]["termsUrl"]), 4)
