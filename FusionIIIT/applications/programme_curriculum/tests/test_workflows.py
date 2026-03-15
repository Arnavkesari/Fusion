from .base_setup import FusionBaseTestCase
from programme_curriculum.models import Course


class CourseWorkflowTests(FusionBaseTestCase):

    def test_student_can_view_courses(self):

        # ARRANGE
        self.auth_token("student")

        # ACT
        response = self.client.get("/api/curriculum/courses/")

        # ASSERT
        self.assertEqual(response.status_code, 200)

    def test_unauthorized_user_cannot_access_courses(self):

        # ACT
        response = self.client.get("/api/curriculum/courses/")

        # ASSERT
        self.assertEqual(response.status_code, 401)