from django.shortcuts import render
from time import gmtime, strftime

def index(request):
    context = {
        'time': strftime("%I:%M %p", gmtime()),          
        'date': strftime("%B %d, %Y", gmtime())        
    }
    return render(request, 'time_display/index.html', context)