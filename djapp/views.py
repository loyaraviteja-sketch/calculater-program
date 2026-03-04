from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
# def demo(request):
#     return HttpResponse("NEW PROJECT")

from django.shortcuts import render

def demo(request):
    result = None

    if request.method == "POST":
        num1 = int(request.POST.get("fn"))
        num2 = int(request.POST.get("sn"))
        operator = request.POST.get("operator")

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            result = num1 / num2

    return render(request, "demo.html", {"result": result})
