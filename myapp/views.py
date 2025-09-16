from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.

def ping(request):
    return JsonResponse({"message": "pong"})


def sum_view(request):
    a_raw = request.GET.get("a", "0")
    b_raw = request.GET.get("b", "0")

    try:
        a = int(a_raw)
        b = int(b_raw)
    except ValueError:
        return JsonResponse({"error": "Invalid input: a and b must be integers"}, status=400)

    return JsonResponse({"result": a + b})
