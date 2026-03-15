import factory
from programme_curriculum.models import Course


class CourseFactory(factory.django.DjangoModelFactory):

    class Meta:
        model = Course

    course_code = factory.Sequence(lambda n: f"CS{100+n}")
    course_name = factory.Faker("sentence", nb_words=3)
    credits = 4