from rest_framework import serializers
from django.conf import settings

from students.models import Course


class CourseSerializer(serializers.ModelSerializer):

    def validate_students(self, value):
        max_students = getattr(settings, 'MAX_STUDENTS_PER_COURSE', 20)
        if len(value) > max_students:
            raise serializers.ValidationError(
                f'Количество студентов на курсе не может превышать {max_students}'
            )
        return value

    class Meta:
        model = Course
        fields = ("id", "name", "students")
