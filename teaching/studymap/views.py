
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from .models import Student


def homepage(request):
    return render(request, 'homepage.html')


def intropage(request):
    return render(request, 'intropage.html')


def signup(request):

    if request.method == 'POST':

        name = request.POST.get('name', '')
        phone = request.POST.get('phone', '')
        student_class = request.POST.get('student_class', '')
        syllabus = request.POST.get('syllabus', '')
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if password != confirm_password:
            return render(request, 'signup.html', {
                'error': 'Passwords do not match',
                'name': name,
                'phone': phone,
                'student_class': student_class,
                'syllabus': syllabus
            })

        if User.objects.filter(username=phone).exists():
            return render(request, 'signup.html', {
                'error': 'Phone number already registered',
                'name': name,
                'phone': phone,
                'student_class': student_class,
                'syllabus': syllabus
            })

        user = User.objects.create_user(
            username=phone,
            password=password,
            first_name=name
        )

        Student.objects.create(
            user=user,
            phone=phone,
            student_class=student_class,
            syllabus=syllabus
        )

        auth_login(request, user)

        return redirect('homepage')

    return render(request, 'signup.html')


def login(request):
    if request.method == 'POST':
        phone = request.POST.get('phone')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=phone,
            password=password
        )

        if user is not None:
            auth_login(request, user)
            return redirect('homepage')

        return render(request, 'login.html', {
            'error': 'Invalid phone number or password'
        })

    return render(request, 'login.html')


@login_required
def account(request):
    student = Student.objects.filter(user=request.user).first()

    if request.method == 'POST' and student:
        student.phone = request.POST.get('phone')
        student.student_class = request.POST.get('student_class')
        student.syllabus = request.POST.get('syllabus')
        student.save()

        return redirect('account')

    return render(request, 'account.html', {
        'student': student
    })


def materials(request):
    return render(request, 'materials.html')


def question(request):
    return render(request, 'question.html')


def ask(request):
    return render(request, 'ask.html')


def exam(request):
    return render(request, 'exam.html')


def logout(request):
    if request.method == 'POST':
        auth_logout(request)

    return redirect('login')
