from rest_framework import status
from .base_setup import FusionBaseTestCase


API_SCHEMA = [

    {
        "name": "Fetch All Courses",
        "url": "/api/curriculum/courses/",
        "method": "GET",
        "role_required": "student",
        "payload": None,
        "expected_success_code": status.HTTP_200_OK
    },

    {
        "name": "Create Course",
        "url": "/api/curriculum/courses/create/",
        "method": "POST",
        "role_required": "admin",
        "payload": {
            "course_code": "CS999",
            "course_name": "Advanced AI",
            "credits": 4
        },
        "expected_success_code": status.HTTP_201_CREATED
    }

]


class APISchemaValidationTests(FusionBaseTestCase):

    def test_endpoints_against_schema(self):

        for endpoint in API_SCHEMA:

            with self.subTest(endpoint=endpoint["name"]):

                # Negative Test (Unauthorized)
                self.client.credentials()

                if endpoint["method"] == "GET":
                    res = self.client.get(endpoint["url"])
                else:
                    res = self.client.post(endpoint["url"], endpoint["payload"])

                self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

                # Positive Test
                self.auth_token(endpoint["role_required"])

                if endpoint["method"] == "GET":
                    res = self.client.get(endpoint["url"])
                else:
                    res = self.client.post(endpoint["url"], endpoint["payload"])

                self.assertEqual(res.status_code, endpoint["expected_success_code"])
                