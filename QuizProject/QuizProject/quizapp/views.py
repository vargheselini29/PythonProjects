from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .models import Question

from .models import CSSQuestion
from .models import HTMLQuestion
#To allow only logged-in users to access quiz pages, use Django's login_required decorator.
from django.contrib.auth.decorators import login_required

# Reusable Quiz Scoring Function
def calculate_score(request, questions):
    score = 0

    for question in questions:
        selected = request.POST.get(str(question.id))

        if selected == question.answer:
            score += 1
    percentage = (score / questions.count()) * 100

    if percentage < 50:
        message = "Practice More"
    elif percentage < 80:
        message = "Good Job"
    else:
        message = "Excellent Work"

    return {
        'score': score,
        'total': questions.count(),
        'message': message
    }


# Create your views here.

def blog(request):
    return render(request, 'blog.html')
def html_tutorial(request):
    return render(request, 'HTMLTutorialpage.html')
def css_tutorial(request):
    return render(request, 'CSSTutorialpage.html')
def pythontutorial(request):
    return render(request, 'pythontutorial.html')
def ContactUs(request):
    return render(request, 'ContactUs.html')

def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        # Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')


        User.objects.create_user(username=username, password=password)
        messages.success(request, "Account created successfully")

        return redirect('login')

    return render(request, 'signup.html')


def login_view(request):
    if request.method == "GET":

        messages.info(request, "Please login to access the quiz.")

    if request.method == 'POST':
        # username = request.POST.get('username')
        #
        # password = request.POST.get("password")

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request,username=username, password=password)

        if user is not None:
                    login(request, user)
                    return redirect('blog')
        else:
            messages.error(request, "Invalid Username or Password")



    return render(request, 'login.html')
def logout_view(request):
    logout(request)
    return redirect('home')

@login_required(login_url='login')

def quiz(request):
    # if not request.user.is_authenticated:
    #     messages.warning(request, "Please login to access the quiz.")
    #     return redirect('login')

    questions = Question.objects.all()

    if request.method == 'POST':
        result = calculate_score(request, questions)
        result['quiz_name'] = 'quiz'  # Python quiz URL name

        return render(request, 'result.html', result)


    return render(request, 'quiz.html', {'questions': questions})

@login_required(login_url='login')
def css_quiz(request):
    # if not request.user.is_authenticated:
    #     messages.warning(request, "Please login to access the quiz.")
    #     return redirect('login')

    questions = CSSQuestion.objects.all()
    if request.method == 'POST':
        result=calculate_score(request, questions)
        result['quiz_name'] = 'css_quiz'

        return render(request, 'result.html', result)

    return render(request, 'css_quiz.html', {
        'questions': questions

    })

@login_required(login_url='login')

def html_quiz(request):
    # if not request.user.is_authenticated:
    #     messages.warning(request, "Please login to access the quiz.")
    #     return redirect('login')

    questions = HTMLQuestion.objects.all()
    if request.method == 'POST':
        result=calculate_score(request, questions)
        result['quiz_name'] = 'HtmlQuiz'

        return render(request, 'result.html', result)

    return render(request, 'HtmlQuiz.html', {
        'questions': questions
    })


