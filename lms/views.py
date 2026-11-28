"""LMS views."""

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Course, Enrollment, Lesson, LessonProgress


def course_list(request):
    """List all active courses."""
    courses = Course.objects.filter(is_active=True)
    return render(request, "lms/course_list.html", {"courses": courses})


def course_detail(request, slug):
    """Show a course and its lessons."""
    course = get_object_or_404(Course, slug=slug, is_active=True)
    lessons = course.lessons.all()
    enrolled = False
    if request.user.is_authenticated:
        enrolled = Enrollment.objects.filter(user=request.user, course=course).exists()
    return render(
        request,
        "lms/course_detail.html",
        {"course": course, "lessons": lessons, "enrolled": enrolled},
    )


@login_required
def enroll(request, slug):
    """Enroll the current user in a course."""
    course = get_object_or_404(Course, slug=slug, is_active=True)
    Enrollment.objects.get_or_create(user=request.user, course=course)
    return redirect("course_detail", slug=slug)


@login_required
def lesson_detail(request, slug, lesson_id):
    """Show a lesson and mark progress."""
    course = get_object_or_404(Course, slug=slug, is_active=True)
    lesson = get_object_or_404(Lesson, id=lesson_id, course=course)
    LessonProgress.objects.get_or_create(user=request.user, lesson=lesson)
    return render(
        request,
        "lms/lesson_detail.html",
        {"course": course, "lesson": lesson},
    )


@login_required
def my_courses(request):
    """List the user's enrolled courses."""
    enrollments = Enrollment.objects.filter(user=request.user)
    return render(request, "lms/my_courses.html", {"enrollments": enrollments})
