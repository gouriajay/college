from django.shortcuts import render, redirect

teachers_data = ['Mohan Sir', 'Kavya Miss']

def teacher_list(request):
    message = "Welcome to Teachers Page"
    return render(request, 'teachers/teacher_list.html', {
        'teachers': teachers_data,
        'message': message
    })

def add_teacher(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        if name:
            teachers_data.append(name)
        return redirect('teachers:list')

    return render(request, 'teachers/teacher_form.html')
