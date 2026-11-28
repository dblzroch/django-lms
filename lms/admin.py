"""LMS admin."""

from django.contrib import admin

from .models import Certificate, Course, Enrollment, Lesson, LessonProgress

admin.site.register(Course)
admin.site.register(Lesson)
admin.site.register(Enrollment)
admin.site.register(LessonProgress)
admin.site.register(Certificate)
