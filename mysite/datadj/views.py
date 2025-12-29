from django.shortcuts import render

import datetime


def home(request):
    massage = {
        'title': 'Welcome to DataDJ',
        'date': datetime.datetime.now()
    }
    return render (request, 'datadj/home.html', massage) 

