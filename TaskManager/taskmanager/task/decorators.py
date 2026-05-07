from django.shortcuts import redirect


def is_authenticate(fn):

    def wrapper(request,*args,**kwargs):

        if not request.user.is_authenticated:

            return redirect('login')
        
        else:

            return fn(request,*args,**kwargs)
        
        
    return wrapper