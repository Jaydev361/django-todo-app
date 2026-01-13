from django.shortcuts import redirect
from django.contrib.auth import logout
from django.contrib import messages

class AdminAccessMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # CASE 1: Accessing /admin/
        if request.path.startswith('/admin/'):
            # Guest trying to access admin
            if not request.user.is_authenticated:
                messages.info(request, "Please login with an Administrator account to access the backend.")
                return redirect('login')
            
            # Logged-in regular user trying to access admin
            elif not request.user.is_staff:
                messages.error(request, "Access Denied: You do not have Administrative privileges.")
                return redirect('home')

        # # CASE 2: Staff/Superuser navigating to the main site
        # elif request.user.is_authenticated and request.user.is_staff:
        #     # Don't logout if they are on authentication pages
        #     auth_paths = ['/login/', '/logout/', '/signup/']
        #     if not any(request.path.startswith(p) for p in auth_paths):
        #         logout(request) # This clears 'Jaydev' session
        #         # MUST add message AFTER logout to ensure it survives to the next page
        #         messages.warning(request, "Admin session cleared. Please login as a user to continue.")
        #         return redirect('login')
        
        return self.get_response(request)