from django.http import HttpResponse,HttpResponseNotFound

def handler404(request, exception):
    msg= '<h1> 404: page not found</h1> <br><br> <button ><a  href="{% url "index" %}">go to home page</a></button>'
    return HttpResponseNotFound(msg)