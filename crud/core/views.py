from django.shortcuts import render
from django.views import View

from .models import Messege
import re   # ✅ ADD THIS

def home(request):
    return render(request, "core/home.html")

def about(request):
    if request.method == "POST":
        form_type = request.POST.get('form_type')

        if form_type == "Messege":
            name = request.POST.get('name')
            email = request.POST.get('email')
            profession = request.Post.get('profession')
            messege = request.Post.get('messege')

            # ✅ EMAIL VALIDATION
            pattern = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'

            if "@" not in email or "." not in email:
                return render(request, 'core/portfolio.html', {
                "error": "Invalid email ❌"
            })
    return render(request, 'core/portfolio.html')

def test(request):
    return render(request, 'core/test.html')

def tushar(request):
    return render(request, 'core/myportfolio.html')
 