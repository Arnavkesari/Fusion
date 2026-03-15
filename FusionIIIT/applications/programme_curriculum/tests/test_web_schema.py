from django.test import TestCase
from .base_setup import FusionBaseTestCase


WEB_SCHEMA = [

    {
        "name": "Course Page",
        "url": "/curriculum/courses/",
        "role_required": "student",
        "expected_success_code": 200
    }

]


class WebSchemaTests(FusionBaseTestCase):

    def test_web_pages(self):

        for page in WEB_SCHEMA:

            with self.subTest(page=page["name"]):

                self.auth_session(page["role_required"])

                res = self.client.get(page["url"])

                self.assertEqual(res.status_code, page["expected_success_code"])