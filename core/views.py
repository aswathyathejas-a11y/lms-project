from django.shortcuts import render, redirect, get_object_or_404

from .models import *

from .forms import CourseForm


def home(request):

    return render(request, 'home.html')


def course_list(request):

    courses = Course.objects.all()

    return render(request, 'course_list.html', {
        'courses': courses
    })


def course_detail(request, id):

    course = get_object_or_404(Course, id=id)

    modules = Module.objects.filter(course=course)

    return render(request, 'course_detail.html', {
        'course': course,
        'modules': modules
    })


def add_course(request):

    if request.method == 'POST':

        form = CourseForm(request.POST)

        if form.is_valid():

            course = form.save(commit=False)

            course.instructor = request.user

            course.save()

            return redirect('course_list')

    else:

        form = CourseForm()

    return render(request, 'add_course.html', {
        'form': form
    })
