from django.shortcuts import render, redirect

students_data = ['Dhanya', 'Sanju', 'Anu']

def student_list(request):
    message = "Welcome to Students Page"
    return render(request, 'students/student_list.html', {
        'students': students_data,
        'message': message
    })

def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        if name:
            students_data.append(name)
        return redirect('students:list')

    return render(request, 'students/student_form.html')
