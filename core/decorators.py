#optional
#if you want cleaner code, you can create a reusable decorator
from django.shortcuts import redirect
from django.contrib import messages

def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, "You must be Loggd in.")
            return redirect('login')
        
        # Check if the user is an admin
        if not hasattr(request.user, 'userprofile')or not request.user.userprofile.is_admin:
            messages.error(request, "Admin access required.")
            return redirect('home')
        
        return view_func(request, *args, **kwargs)
    return wrapper
