from django.shortcuts import render,redirect,get_object_or_404
from django.http import JsonResponse
from .forms import subjectform
from .models import Subjects
from .models import Courses, Teachers
from .forms import courseform, teacherform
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
    

    subjects = Subjects.objects.all()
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

    data = Teachers.objects.filter(is_archived=False)


    subjects = Subjects.objects.all()
    teacher_forms = [(e, teacherform(instance=e)) for e in data]


    context = {
        'teacher_forms': teacher_forms,
        
        'subjects': subjects,

        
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