from django.shortcuts import render, redirect

def form(request):
    return render(request, 'dojo_survey/form.html')

def result(request):
    if request.method == "POST":
        name = request.POST.get("name")
        dojo_location = request.POST.get("dojo_location")
        favorite_language = request.POST.get("favorite_language")
        notes = request.POST.get("notes")

        context = {
            "name": name,
            "dojo_location": dojo_location,
            "favorite_language": favorite_language,
            "notes": notes
        }

        return render(request, 'dojo_survey/result.html', context)

    return redirect('form')