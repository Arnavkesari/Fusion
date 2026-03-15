from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token


class FusionBaseTestCase(APITestCase):

    def setUp(self):
        """Creates standard ERP users"""

        # Student
        self.student_user = User.objects.create_user(
            username="23BCS265",
            password="testpassword123"
        )

        # Faculty
        self.faculty_user = User.objects.create_user(
            username="faculty_cs",
            password="testpassword123"
        )

        # Admin
        self.admin_user = User.objects.create_superuser(
            username="erp_admin",
            password="testpassword123"
        )

        # Tokens
        self.student_token = Token.objects.create(user=self.student_user)
        self.faculty_token = Token.objects.create(user=self.faculty_user)
        self.admin_token = Token.objects.create(user=self.admin_user)

    def auth_session(self, role="student"):
        """Login using session auth"""

        users = {
            "student": "23BCS265",
            "faculty": "faculty_cs",
            "admin": "erp_admin"
        }

        self.client.login(
            username=users[role],
            password="testpassword123"
        )

    def auth_token(self, role="student"):
        """Login using DRF token"""

        tokens = {
            "student": self.student_token.key,
            "faculty": self.faculty_token.key,
            "admin": self.admin_token.key
        }

        self.client.credentials(
            HTTP_AUTHORIZATION="Token " + tokens[role]
        )