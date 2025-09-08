from django.shortcuts import render,redirect
from django.contrib.auth.models import User,auth
# Create your views here.

def index(request):
    return render(request,"index.html")
def about(request):
    return render(request,"about.html")


def logu(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = auth.authenticate(username=username, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('index')
        else:
            # Optional: send error message
            return redirect('login')
    return render(request, 'login.html')



def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            # Optional: send error message
            return redirect('register')
        elif User.objects.filter(email=email).exists():
            # Optional: send error message
            return redirect('register')
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()
            return redirect('login')
    else:
        return render(request, 'register.html')










def reset(request):
    return render(request,"reset.html")
def shop(request):
    return render(request,"shop.html")
def forgot(request):
    return render(request,"forgot.html")
def product(request):
    return render(request,"single_product.html")
def cart(request):
    return render(request,"cart.html")
def blog(request):
    return render(request,"blog.html")
def contact(request):
    return render(request,"contact.html")