from django.http import HttpResponse
from datetime import date

def newyear_view(request):
    today= date.today()
    if today.month==12 and today.day==25:
        return HttpResponse("YES HAPPY NEW YEAR")
    else:
        return HttpResponse("NO")

    