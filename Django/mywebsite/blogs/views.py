from django.http import HttpResponse

# Create your views here.


def blogposts(request):
    return HttpResponse("My first website made it by learning Tutedude")
