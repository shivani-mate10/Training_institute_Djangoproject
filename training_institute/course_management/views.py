from django.shortcuts import render,redirect,get_object_or_404
from django.http import JsonResponse
from .forms import subjectform
from .models import Subjects
from .models import Courses, Teachers, Batches,Subject_teacher,Students, Enrollments,Marks
from .forms import courseform, teacherform,batchform
from django.db.models import Q
from django.core.paginator import Paginator


# Create your views here.

def subject_list(request):
    print("AJAX HEADER:", request.headers.get('x-requested-with'))

    query = request.GET.get('q') 
    data=Subjects.objects.filter(is_archive=False)

    if query:
        data = data.filter(
            Q(subject_name__icontains=query)) .distinct()
    
    
    paginator1=Paginator(data,2)
    page_number=request.GET.get('page')
    data_per_page=paginator1.get_page(page_number)

    subject_data = [(e, subjectform(instance=e)) for e in data_per_page]
    
    # subject_forms = [(e, subjectform(instance=e)) for e in data]


    context = {
        # 'subject_forms': subject_forms,
        'subject_data':subject_data,
        'data_per_page':data_per_page,
        'query': query
    }

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return render(request, 'tabel.html', context)


    return render(request, 'subject_list.html', context)

    # if request.headers.get('x-requested-with') == 'XMLHttpRequest':
    #     return render(
    #         request,
    #         'tabel.html',
    #         {'subject_forms': subject_forms}
    #     )


    # return render(
    #     request,
    #     'subject_list.html',
    #     {
    #         'subject_forms': subject_forms,
    #         'form': subjectform()
    #     }
    # )

    # return render(request,'employee_list.html',{'employees':data,'form':form,'employee_forms':employee_forms})


def add_subject(request):
    if request.method=='POST':
        form=subjectform(request.POST)

        if form.is_valid:
            form.save()

            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({"success":True})
    return redirect('subject_list')

def update_subject(request,id):
    subject=get_object_or_404(Subjects,id=id)
    if request.method=='POST':

        form=subjectform(request.POST,instance=subject)
        if form.is_valid:
            form.save()
            
        
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({"success": True})
    return redirect('subject_list')



def delete_subject(request, id):
    if request.method == "POST":
        subject= get_object_or_404(Subjects, id=id)
        subject.is_archive = True
        subject.save()
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({"success": True})


    return redirect('subject_list')

###################Courses views#########################################################################################



# def course_list(request):
#     print("AJAX HEADER:", request.headers.get('x-requested-with'))

#     data=Courses.objects.filter(is_archived=False)

#     query = request.GET.get('q')

#     if query:
#         data = data.filter(
#         Q(course_name__icontains=query) |
#         Q(subjects__subject_name__icontains=query)
#         )
#     subjects = Subjects.objects.all()

    
#     course_forms = [(e, courseform(instance=e)) for e in data]

#     if request.headers.get('x-requested-with') == 'XMLHttpRequest':
#         return render(
#             request,
#             'course_table.html',
#             {'course_forms': course_forms},
#             {'subjects':subjects}
#         )


#     return render(
#         request,
#         'course_list.html',
#         {
#             'course_forms': course_forms,
#             'subjects': subjects
#         }
#     )

    # return render(request,'employee_list.html',{'employees':data,'form':form,'employee_forms':employee_forms})


def course_list(request):
    print("AJAX HEADER:", request.headers.get('x-requested-with'))

    query = request.GET.get('q')  

    subject_id = request.GET.get('subject')


    data = Courses.objects.filter(is_archived=False)

    if query:
        data = data.filter(
            Q(course_name__icontains=query)
        ).distinct()
    
    if subject_id:
        data = data.filter(subjects__id=subject_id)
    

    subjects = Subjects.objects.filter(is_archive=False)
    # course_forms = [(e, courseform(instance=e)) for e in data]

    paginator1=Paginator(data,2)
    page_number=request.GET.get('page')
    data_per_page=paginator1.get_page(page_number)

    course_data = [(e, courseform(instance=e)) for e in data_per_page]
    


    context = {
        # 'course_forms': course_forms,
        'course_data':course_data,
        'data_per_page':data_per_page,
        'subjects': subjects,
        'query': query,
        'subject_id':subject_id

        
    }

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return render(request, 'course_table.html', context)


    return render(request, 'course_list.html', context)



def add_course(request):
    if request.method=='POST':
        course_name = request.POST.get('course_name')
        subject_ids = request.POST.getlist('subjects[]') 

        course = Courses.objects.create(course_name=course_name)
        course.subjects.set(subject_ids) 
        course.save()

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({"success":True})
    return redirect('course_list')


def update_course(request,id):
    course=get_object_or_404(Courses,id=id)
    if request.method=='POST':

        course.course_name = request.POST.get('course_name')
        subject_ids = request.POST.getlist('subjects[]')

        course.subjects.set(subject_ids)
        course.save()
        
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({"success": True})
       
    return redirect('course_list')



def delete_course(request, id):
    if request.method == "POST":
        course= get_object_or_404(Courses, id=id)
        course.is_archived = True
        course.save()
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({"success": True})


    return redirect('course_list')


############################################# Teacher################################################################

def teacher_list(request):
    print("AJAX HEADER:", request.headers.get('x-requested-with'))

    query = request.GET.get('q')  

    subject_id = request.GET.get('subject')


    data = Teachers.objects.filter(is_archived=False)

    if query:
        data = data.filter(
            Q(teacher_name__icontains=query)
        ).distinct()
    
    if subject_id:
        data = data.filter(subjects__id=subject_id)

    subjects = Subjects.objects.filter(is_archive=False)

    paginator1=Paginator(data,2)
    page_number=request.GET.get('page')
    data_per_page=paginator1.get_page(page_number)

    teacher_data = [(e, teacherform(instance=e)) for e in data_per_page]
    # teacher_forms = [(e, teacherform(instance=e)) for e in data]


    context = {
        'teacher_data': teacher_data,
        'data_per_page':data_per_page,
        'subjects': subjects,
        'query': query,
        'subject_id':subject_id
 
    }

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return render(request, 'teacher_table.html', context)


    return render(request, 'teacher_list.html', context)



def add_teacher(request):
    if request.method=='POST':
        teacher_name = request.POST.get('teacher_name')
        subject_ids = request.POST.getlist('subjects[]') 

        teacher = Teachers.objects.create(teacher_name=teacher_name)
        teacher.subjects.set(subject_ids) 
        teacher.save()

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({"success":True})
    return redirect('teacher_list')


def update_teacher(request,id):
    teacher=get_object_or_404(Teachers,id=id)
    if request.method=='POST':

        teacher.teacher_name = request.POST.get('teacher_name')
        subject_ids = request.POST.getlist('subjects[]')

        teacher.subjects.set(subject_ids)
        teacher.save()
        
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({"success": True})
       
    return redirect('teacher_list')



def delete_teacher(request, id):
    if request.method == "POST":
        teacher= get_object_or_404(Teachers, id=id)
        teacher.is_archived = True
        teacher.save()
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({"success": True})


    return redirect('teacher_list')


###########################################################Batch#############################################



def batch_list(request):
    batches = Batches.objects.filter(is_archived=False)
    courses = Courses.objects.filter(is_archived=False)

    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        return render(request, "batch_table.html", {
            "batches": batches
        })

    return render(request, "batch_list.html", {
        "batches": batches,
        "courses": courses
    })




def add_batch(request):
    if request.method == 'POST':
        try:
            batch_name = request.POST.get('batch_name')
            start_date = request.POST.get("start_date")
            duration = request.POST.get("duration")
            course_id = request.POST.get("course")

            
            if not all([batch_name, start_date, duration, course_id]):
                return JsonResponse({
                    "status": "error",
                    "message": "All fields are required!"
                })

            course = Courses.objects.get(id=course_id)

       
            batch = Batches.objects.create(
                batch_name=batch_name,
                course=course,
                start_date=start_date,
                duration=duration
            )

            
            subjects = course.subjects.all()
            mapping_count = 0
            
            for subject in subjects:
                teacher_field_name = f"teacher_{subject.id}"
                teacher_id = request.POST.get(teacher_field_name)
                
                if teacher_id:
                    try:
                        teacher = Teachers.objects.get(id=teacher_id)
                        
                        Subject_teacher.objects.create(
                            batch=batch,
                            subject=subject,
                            teacher=teacher
                        )
                        mapping_count += 1
                        
                    except Teachers.DoesNotExist:
                        
                        pass

            if request.headers.get("x-requested-with") == "XMLHttpRequest":
                return JsonResponse({
                    "status": "success",
                    "message": f"Batch added successfully with {mapping_count} subject-teacher mappings!"
                })

            return redirect("batch_list")
            
        except Courses.DoesNotExist:
            return JsonResponse({
                "status": "error",
                "message": "Course not found!"
            })
        except Exception as e:
            return JsonResponse({
                "status": "error",
                "message": f"An error occurred: {str(e)}"
            })

    return JsonResponse({
        "status": "error",
        "message": "Invalid request method"
    })




def update_batch(request, id):
    batch = get_object_or_404(Batches, id=id)

    if request.method == "POST":
        try:
            batch.batch_name = request.POST.get("batch_name")
            batch.start_date = request.POST.get("start_date")
            batch.duration = request.POST.get("duration")

            course_id = request.POST.get("course")
            batch.course = get_object_or_404(Courses, id=course_id)
            batch.save()

            
            course = batch.course
            subjects = course.subjects.all()
            
            mapping_count = 0
            for subject in subjects:
                teacher_field_name = f"teacher_{subject.id}"
                teacher_id = request.POST.get(teacher_field_name)
                
                if teacher_id:
                    try:
                        teacher = Teachers.objects.get(id=teacher_id)
                        
                        
                        Subject_teacher.objects.update_or_create(
                            batch=batch,
                            subject=subject,
                            defaults={'teacher': teacher}
                        )
                        mapping_count += 1
                        
                    except Teachers.DoesNotExist:
                        pass
                else:
                   
                    Subject_teacher.objects.filter(
                        batch=batch,
                        subject=subject
                    ).delete()

            return JsonResponse({
                "status": "success",
                "message": f"Batch updated successfully with {mapping_count} subject-teacher mappings!"
            })

        except Exception as e:
            return JsonResponse({
                "status": "error",
                "message": f"An error occurred: {str(e)}"
            })

    return JsonResponse({
        "status": "error",
        "message": "Invalid request"
    })




def delete_batch(request, id):
    if request.method == "POST":
        batch= get_object_or_404(Batches, id=id)
        batch.is_archived = True
        batch.save()
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({"success": True})


    return redirect('batch_list')



def subject_teacher_list(request):
    course_id = request.GET.get("course_id")
    batch_id = request.GET.get("batch_id")
    course = Courses.objects.get(id=course_id)

    subjects_data = []

    for sub in course.subjects.all():

        teachers = Teachers.objects.filter(subjects=sub)

        selected_teacher_id = None
        if batch_id:
            mapping = Subject_teacher.objects.filter(
                batch_id=batch_id,
                subject=sub
            ).first()

            if mapping:
                selected_teacher_id = mapping.teacher.id

        subjects_data.append({
            "id": sub.id,
            "name": sub.subject_name,
            "selected_teacher":selected_teacher_id,
            "teachers": [
                {"id": t.id, "name": t.teacher_name}
                for t in teachers
            ]
        })

    return JsonResponse({"subjects": subjects_data})


#################################################students##############################################
def student_list(request):
    students = Students.objects.filter(is_archived=False)

   
    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        return render(request, "student_table.html", {
            "students": students
        })

    return render(request, "student_list.html", {
        "students": students,
       
    })


def add_student(request):
    if request.method=='POST':
        student_name = request.POST.get('student_name')
        birth_date = request.POST.get("birth_date")
        gender = request.POST.get("gender")


        Students.objects.create(
            student_name=student_name,
            birth_date=birth_date,
            gender=gender
        )

        if request.headers.get("x-requested-with") == "XMLHttpRequest":
            return JsonResponse({
                "status": "success",
                "message": "Student added successfully!"
            })

      
        return redirect("student_list")

    return JsonResponse({
        "status": "error",
        "message": "Invalid request"
    })

def update_student(request, id):
    student = get_object_or_404(Students, id=id)

    if request.method == "POST":

        student.student_name = request.POST.get("student_name")
        student.birth_date = request.POST.get("birth_date")
        student.gender = request.POST.get("gender")

        student.save()

        return JsonResponse({
            "status": "success",
            "message": "student updated successfully!"
        })

    return JsonResponse({
        "status": "error",
        "message": "Invalid request"
    })



def delete_student(request, id):
    if request.method == "POST":
        student= get_object_or_404(Students, id=id)
        student.is_archived = True
        student.save()
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({"success": True})


    return redirect('student_list')


####################################Enrollment############################################################################
def enrollment_list(request):
    enrollments = Enrollments.objects.filter(is_archived=False)
    students=Students.objects.filter(is_archived=False)

    batches=Batches.objects.filter(is_archived=False)

    batch_id = request.GET.get('batch')  

    student_id = request.GET.get('student')


    if batch_id:
        enrollments = enrollments.filter(batch_id=batch_id)

    
    if student_id:
        enrollments = enrollments.filter(student__student_name__icontains=student_id)
    
    context={
         "enrollments": enrollments,
         "batch_id":batch_id,
         "student_id":student_id,
         "students":students,
         "batches":batches

    }


    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        return render(request, "enrollment_table.html", context)

    return render(request, "enrollment_list.html", {
        "enrollments": enrollments,
        "students":students,
        "batches":batches
        
    })





def add_enrollment(request):
    if request.method=='POST':
        student_id=request.POST.get("student")
        batch_id=request.POST.get("batch")


        if student_id and batch_id:
            student = Students.objects.get(id=student_id)
            batch = Batches.objects.get(id=batch_id)
            
           
            Enrollments.objects.create(student=student, batch=batch)

            if request.headers.get("x-requested-with") == "XMLHttpRequest":
                return JsonResponse({
                    "status": "success",
                    "message": "Enrollment is succesfull"
                })

      
        return redirect("enrollment_list")

    return JsonResponse({
        "status": "error",
        "message": "Invalid request"
    })


def delete_enrollment(request, id):
    if request.method == "POST":
        enrollment= get_object_or_404(Enrollments, id=id)
        enrollment.is_archived = True
        enrollment.save()
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({"success": True})


    return redirect('enrollment_list')


############################

def batch_enrollments(request, batch_id):
    batch = get_object_or_404(Batches, id=batch_id)

    enrollments = Enrollments.objects.filter(
        batch=batch,
        is_archived=False
    )

    context = {
        "batch": batch,
        "enrollments": enrollments
    }

    return render(request, "batch_enrollments.html", context)


###################################################################################

def add_marks(request, enrollment_id):
    enrollment = get_object_or_404(Enrollments, id=enrollment_id)
    batch = enrollment.batch
    course = batch.course
    
    if request.method == "POST":
        try:
            
            subjects = Subjects.objects.filter(courses=course, is_archive=False)
            
            
            for subject in subjects:
                mark_field = f"mark_{subject.id}"
                mark_value = request.POST.get(mark_field)
                
                if mark_value and mark_value.isdigit():
                    mark_obj, created = Marks.objects.update_or_create(
                        enrollment=enrollment,
                        course=course,
                        subject=subject,
                        defaults={'mark': int(mark_value)}
                    )
            
            return JsonResponse({
                "status": "success",
                "message": "Marks saved successfully!"
            })
            
        except Exception as e:
            return JsonResponse({
                "status": "error",
                "message": f"An error occurred: {str(e)}"
            })
    
    
    subjects = Subjects.objects.filter(courses=course, is_archive=False)
    
    
    existing_marks = Marks.objects.filter(enrollment=enrollment)
    marks_dict = {mark.subject.id: mark.mark for mark in existing_marks}

    all_marks = [mark.mark for mark in existing_marks]
    avg_mark = sum(all_marks) / len(all_marks) if all_marks else 0
    
    subjects_data = []
    for subject in subjects:
        subjects_data.append({
            "id": subject.id,
            "name": subject.subject_name,
            "mark": marks_dict.get(subject.id), 
        })
    
    return JsonResponse({
        "student_id":enrollment.student.id,
        "student_name": enrollment.student.student_name,
        "batch_name": batch.batch_name,
        "course_name": course.course_name,
        "subjects": subjects_data,
        "average_mark": round(avg_mark, 2)
    })

























###################################################################################################################################################
# def get_subjects_by_course(request):
#     course_id = request.GET.get("course_id")

#     course = Courses.objects.get(id=course_id)

#     subjects = course.subjects.all()

#     data = []
#     for sub in subjects:
#         data.append({
#             "id": sub.id,
#             "name": sub.subject_name
#         })

#     return JsonResponse({"subjects": data})





############Add batch ###########

# def add_batch(request):
#     if request.method=='POST':
#         batch_name = request.POST.get('batch_name')
#         start_date = request.POST.get("start_date")
#         duration = request.POST.get("duration")
#         course_id = request.POST.get("course")

#         course = Courses.objects.get(id=course_id)

#         batch=Batches.objects.create(
#             batch_name=batch_name,
#             course=course,
#             start_date=start_date,
#             duration=duration
#         )

#         subjects=course.subjects.all()

#         for subject in subjects:
#             # Form field name is "teacher_{subject.id}"
#             teacher_field_name = f"teacher_{subject.id}"
#             teacher_id = request.POST.get(teacher_field_name)
            
#             # If a teacher was selected for this subject
#             if teacher_id:
#                 teacher = Teachers.objects.get(id=teacher_id)
                
#                 # Create Subject_teacher record
#                 Subject_teacher.objects.create(
#                     batch=batch,
#                     subject=subject,
#                     teacher=teacher
#                 )

#         if request.headers.get("x-requested-with") == "XMLHttpRequest":
#             return JsonResponse({
#                 "status": "success",
#                 "message": "Batch added successfully!"
#             })

      
#         return redirect("batch_list")

#     return JsonResponse({
#         "status": "error",
#         "message": "Invalid request"
#     })


##########Update_batch###############
# def update_batch(request, id):
#     batch = get_object_or_404(Batches, id=id)

#     if request.method == "POST":

#         batch.batch_name = request.POST.get("batch_name")
#         batch.start_date = request.POST.get("start_date")
#         batch.duration = request.POST.get("duration")

#         course_id = request.POST.get("course")
#         batch.course = get_object_or_404(Courses, id=course_id)

#         batch.save()

#         return JsonResponse({
#             "status": "success",
#             "message": "Batch updated successfully!"
#         })

#     return JsonResponse({
#         "status": "error",
#         "message": "Invalid request"
#     })


##############################################
# def add_marks(request, enrollment_id):
#     enrollment = get_object_or_404(Enrollments, id=enrollment_id)

#     batch = enrollment.batch
#     course = batch.course
#     subjects = Subjects.objects.filter(courses=course, is_archive=False)

#     context = {
#         "enrollment": enrollment,
#         "batch": batch,
#         "course": course,
#         "subjects": subjects,
#     }

#     return render(request, "add_marks.html", context)