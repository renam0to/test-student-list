from django.shortcuts import render

STUDENTS = [
    {
        'id': 1,
        'name': 'Juan Dela Cruz',
        'course': 'BSIT',
        'year': 3,
        'section': 'A',
        'course_section': 'BSIT - 3A',
        'birthday': 'May 14, 2007 (Age 19)',
    },
    {
        'id': 2,
        'name': 'Maria Clara Santos',
        'course': 'BSIT',
        'year': 4,
        'section': 'B',
        'course_section': 'BSIT - 4B',
        'birthday': 'October 22, 2006 (Age 20)',
    },
    {
        'id': 3,
        'name': 'Gabriel Reyes',
        'course': 'BSIT',
        'year': 1,
        'section': 'C',
        'course_section': 'BSIT - 1C',
        'birthday': 'February 8, 2008 (Age 18)',
    },
]

def login_view(request):
    return render(request, 'portal/login.html')

def student_list(request):
    selected_id = request.GET.get('student')
    selected_student = None

    if selected_id:
        for student in STUDENTS:
            if str(student['id']) == selected_id:
                selected_student = student
                break

    context = {
        'students': STUDENTS,
        'selected_student': selected_student,
    }
    return render(request, 'portal/student_list.html', context)