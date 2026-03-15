from django.test import TestCase
from programme_curriculum.models import Course
from .factories import CourseFactory


class CourseModelTests(TestCase):

    def test_course_creation(self):

        # Arrange
        course = CourseFactory()

        # Assert
        self.assertIsNotNone(course.id)
        self.assertTrue(course.course_code.startswith("CS"))

    def test_course_code_unique(self):

        # Arrange
        CourseFactory(course_code="CS101")

        # Act + Assert
        with self.assertRaises(Exception):
            CourseFactory(course_code="CS101")