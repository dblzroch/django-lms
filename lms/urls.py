"""lms URL Configuration"""

from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.course_list, name="course_list"),
    path("courses/<slug:slug>/", views.course_detail, name="course_detail"),
    path(
        "courses/<slug:slug>/enroll/",
        views.enroll,
        name="enroll",
    ),
    path(
        "courses/<slug:slug>/lessons/<int:lesson_id>/",
        views.lesson_detail,
        name="lesson_detail",
    ),
    path("my-courses/", views.my_courses, name="my_courses"),
]
