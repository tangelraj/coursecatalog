from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib import messages

from .models import Course
from .forms import CourseForm

def course_list(request):
    q = request.GET.get('q', '').strip()
    level = request.GET.get('level', '').strip()

    qs = Course.objects.all()
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(instructor__icontains=q))
    if level:
        qs = qs.filter(level=level)

    context = {
        'courses': qs,
        'q': q,
        'level': level,
        'levels': Course.LEVEL_CHOICES,
    }
    return render(request, 'courses/course_list.html', context)

def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    return render(request, 'courses/course_detail.html', {'course': course})

def course_create(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course created successfully.')
            return redirect('courses:course_list')
    else:
        form = CourseForm()
    return render(request, 'courses/course_form.html', {'form': form})
