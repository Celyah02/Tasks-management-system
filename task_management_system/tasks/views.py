from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.utils import timezone
from .models import Contributor, Task, Attendance
from .forms import ContributorForm, TaskForm

def home(request):
    contributors = Contributor.objects.all()
    tasks = Task.objects.all()
    return render(request, 'tasks/home.html', {
        'contributors': contributors,
        'tasks': tasks,
    })

def add_contributor(request):
    if request.method == 'POST':
        form = ContributorForm(request.POST)
        if form.is_valid():
            contributor = form.save()
            accepts_json = request.headers.get('Accept') == 'application/json' or request.headers.get('X-Requested-With') == 'XMLHttpRequest'
            if accepts_json:
                return JsonResponse({
                    'id': contributor.id,
                    'name': contributor.name,
                    'email': contributor.email,
                }, status=201)
            return redirect('home')
        else:
            # If the client expects JSON, return validation errors
            accepts_json = request.headers.get('Accept') == 'application/json' or request.headers.get('X-Requested-With') == 'XMLHttpRequest'
            if accepts_json:
                return JsonResponse({'errors': form.errors}, status=400)
    else:
        form = ContributorForm()
    return render(request, 'tasks/add_contributor.html', {'form': form})

def mark_attendance(request):
    contributors = Contributor.objects.all()
    today = timezone.localdate()
    
    if request.method == 'POST':
        # Get existing attendance for today
        existing_attendance = {}
        for attendance in Attendance.objects.filter(date=today):
            existing_attendance[attendance.contributor_id] = attendance
        
        # Process each contributor
        for contributor in contributors:
            is_present = request.POST.get(f'attendance_{contributor.id}') == 'on'
            
            if contributor.id in existing_attendance:
                # Update existing attendance
                attendance = existing_attendance[contributor.id]
                attendance.is_present = is_present
                attendance.save()
            else:
                # Create new attendance record
                Attendance.objects.create(
                    contributor=contributor,
                    date=today,
                    is_present=is_present
                )
        
        messages.success(request, 'Attendance marked successfully!')
        return redirect('attendance_details', date=today.strftime('%Y-%m-%d'))
    
    # Get today's attendance for display
    todays_attendance = {}
    for attendance in Attendance.objects.filter(date=today):
        todays_attendance[attendance.contributor_id] = attendance.is_present
    
    return render(request, 'tasks/mark_attendance.html', {
        'contributors': contributors,
        'todays_attendance': todays_attendance,
        'date': today
    })


def attendance_details(request, date):
    from datetime import datetime
    attendance_date = datetime.strptime(date, '%Y-%m-%d').date()
    
    attendance_records = Attendance.objects.filter(date=attendance_date)
    present_count = attendance_records.filter(is_present=True).count()
    total_count = Contributor.objects.count()
    
    return render(request, 'tasks/attendance_details.html', {
        'attendance_records': attendance_records,
        'date': attendance_date,
        'present_count': present_count,
        'total_count': total_count,
        'absent_count': total_count - present_count
    })

def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task added successfully!')
            return redirect('home')
    else:
        form = TaskForm()
    return render(request, 'tasks/add_task.html', {'form': form})

