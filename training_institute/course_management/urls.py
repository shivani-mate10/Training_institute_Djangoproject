from django.urls import path
from .import views

urlpatterns=[
    path("", views.subject_list,name="subject_list"),
    path("add/", views.add_subject,name="add_subject"),
    path("update/<int:id>",views.update_subject,name="update_subject"),
    path("delete/<int:id>",views.delete_subject,name="delete_subject"),

    path("course/", views.course_list,name="course_list"),
    path("course/add/", views.add_course,name="add_course"),
    path("course/update/<int:id>",views.update_course,name="update_course"),
    path("course/delete/<int:id>",views.delete_course,name="delete_course"),

    path("teacher/", views.teacher_list,name="teacher_list"),
    path("teacher/add/", views.add_teacher,name="add_teacher"),
    path("teacher/update/<int:id>",views.update_teacher,name="update_teacher"),
    path("teacher/delete/<int:id>",views.delete_teacher,name="delete_teacher"),


    path("batch/",views.batch_list,name='batch_list'),
    path("batch/add/", views.add_batch, name="add_batch"),
    path("subject_teacher/",views.subject_teacher_list,name="subject_teacher_list"),
    path("batch/update/<int:id>",views.update_batch,name="update_batch"),
    path("batch/delete/<int:id>",views.delete_batch,name="delete_batch"),

    path("student/",views.student_list,name='student_list'),
    path("student/add/", views.add_student, name="add_student"),
    path("student/update/<int:id>",views.update_student,name="update_student"),
    path("student/delete/<int:id>",views.delete_student,name="delete_student"),


    path("enrollment/",views.enrollment_list,name='enrollment_list'),
    path("enrollment/add/", views.add_enrollment, name="add_enrollment"),
    path("enrollment/delete/<int:id>",views.delete_enrollment,name="delete_enrollment"),

    path("batch/<int:batch_id>/enrollments/", views.batch_enrollments, name="batch_enrollments"),


    path("marks/add/<int:enrollment_id>/", views.add_marks, name="add_marks"),


]
