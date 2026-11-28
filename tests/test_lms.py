"""Tests for django-lms course platform."""

from django.contrib.auth.models import User
from django.db import IntegrityError
from django.test import TestCase
from django.urls import reverse
from lms.models import Course, Enrollment, Lesson, LessonProgress


class CourseModelTests(TestCase):
    def test_course_str(self):
        course = Course.objects.create(
            title="Django Basics", slug="django-basics", price=49.99
        )
        self.assertEqual(str(course), "Django Basics")

    def test_course_get_absolute_url(self):
        course = Course.objects.create(title="Django Basics", slug="django-basics")
        self.assertEqual(course.get_absolute_url(), "/courses/django-basics/")


class LessonModelTests(TestCase):
    def test_lesson_str(self):
        course = Course.objects.create(title="Django Basics", slug="django-basics")
        lesson = Lesson.objects.create(course=course, title="Introduction", order=1)
        self.assertEqual(str(lesson), "Django Basics - Introduction")


class EnrollmentModelTests(TestCase):
    def test_enrollment_str(self):
        user = User.objects.create_user(username="student", password="pass")
        course = Course.objects.create(title="Django Basics", slug="django-basics")
        enrollment = Enrollment.objects.create(user=user, course=course)
        self.assertEqual(str(enrollment), "student - Django Basics")

    def test_enrollment_unique_together(self):
        user = User.objects.create_user(username="student2", password="pass")
        course = Course.objects.create(title="Django Basics", slug="django-basics")
        Enrollment.objects.create(user=user, course=course)
        with self.assertRaises(IntegrityError):
            Enrollment.objects.create(user=user, course=course)


class LessonProgressModelTests(TestCase):
    def test_lesson_progress_str(self):
        user = User.objects.create_user(username="student3", password="***")
        course = Course.objects.create(title="Django Basics", slug="django-basics")
        lesson = Lesson.objects.create(course=course, title="Introduction", order=1)
        progress = LessonProgress.objects.create(user=user, lesson=lesson)
        self.assertEqual(str(progress), "student3 - Introduction")


class CourseViewTests(TestCase):
    def test_course_list_view(self):
        Course.objects.create(title="Course A", slug="course-a", is_active=True)
        Course.objects.create(title="Course B", slug="course-b", is_active=False)
        response = self.client.get(reverse("course_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Course A")
        self.assertNotContains(response, "Course B")

    def test_course_detail_view(self):
        course = Course.objects.create(title="Django Basics", slug="django-basics")
        response = self.client.get(reverse("course_detail", args=[course.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Django Basics")

    def test_course_detail_not_found(self):
        response = self.client.get(reverse("course_detail", args=["nonexistent"]))
        self.assertEqual(response.status_code, 404)


class EnrollmentViewTests(TestCase):
    def test_enroll_requires_login(self):
        course = Course.objects.create(title="Django Basics", slug="django-basics")
        response = self.client.get(reverse("enroll", args=[course.slug]))
        self.assertEqual(response.status_code, 302)

    def test_enroll_success(self):
        user = User.objects.create_user(username="student4", password="pass")
        self.client.login(username="student4", password="pass")
        course = Course.objects.create(title="Django Basics", slug="django-basics")
        response = self.client.get(reverse("enroll", args=[course.slug]))
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Enrollment.objects.filter(user=user, course=course).exists())

    def test_my_courses_requires_login(self):
        response = self.client.get(reverse("my_courses"))
        self.assertEqual(response.status_code, 302)

    def test_my_courses_view(self):
        user = User.objects.create_user(username="student5", password="pass")
        self.client.login(username="student5", password="pass")
        course = Course.objects.create(title="Django Basics", slug="django-basics")
        Enrollment.objects.create(user=user, course=course)
        response = self.client.get(reverse("my_courses"))
        self.assertEqual(response.status_code, 200)
