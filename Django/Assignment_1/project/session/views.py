from django.shortcuts import render, redirect

def session(request):
    if 'key' in request.session:
        request.session['key'] += 1
    else:
        request.session['key'] = 1

    context = {
        'count': request.session['key']
    }
    
    return render(request, 'session/output.html', context)

def destroy(request):
    if 'key' in request.session:
        del request.session['key']
    return redirect('session')    
        
        
        
        
        
        
        
        