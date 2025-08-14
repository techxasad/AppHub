from django.shortcuts import render , redirect , get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login , logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import App
from .forms import AppForm


def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        confirm = request.POST['confirm']

        if password != confirm:
            messages.error(request, "Password do not match!")
            return redirect ('register')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect ('register')
        
        user = User.objects.create_user(username=username , password=password)
        messages.success(request, "User created successfully!")
        return redirect('login')
    return render (request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        
        user = authenticate(request , username= username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid credentials")
            return ('login')
        
    return render (request, 'login.html')

from django.db.models import Q

@login_required
def home(request):
    query = request.GET.get('search','') #'' is the default value if no search query is provided
    if query:
        apps = App.objects.filter(
            Q(name__icontains=query) | Q(category__icontains=query)
        ).order_by('-created_at')
    else:
        # If no search query, return all apps ordered by created_at
        apps = App.objects.all().order_by('-created_at')

    return render(request, 'home.html', {'apps': apps})

def logout_view(request):
    logout(request)
    return redirect('login')

from  .decorators import admin_required

@login_required
def add_app(request):
    if request.method == 'POST':
        form = AppForm(request.POST, request.FILES)
        if form.is_valid():
            app = form.save(commit=False)
            app.created_by = request.user  # Set the user who created the app
            app.save()
            messages.success(request, "app added successfully.")
            return redirect('home')
    else:
        form = AppForm()
    return render(request, 'add_app.html', {'form': form})
    


@login_required
def edit_app(request, pk):
    
    app = get_object_or_404(App, pk=pk)

    if request.method == 'POST':
        form = AppForm(request.POST, request.FILES , instance=app)
        if form.is_valid():
            form.save()
            messages.success(request, "app updated successfully.")
            return redirect('home')
    else:
        form = AppForm (instance=app)
    return render(request, 'edit_app.html', {'form': form})

@login_required
def delete_app(request, pk):

    app = get_object_or_404(App, pk=pk)

    if request.method == 'POST':
        app.delete()
        messages.success(request, "App deleted.")
        return redirect('home')
    return render(request, 'delete_app.html', {'app': app})

def error_404_view(request, exception):
    return render(request, 'error_404.html', status=404)

def error_500_view(request):
    return render(request, 'error_500.html', status=500)


from rest_framework import viewsets , filters
from .serializers import AppSerializer
from .permissions import IsAdminOrReadOnly  # Custom permission class to restrict access

class AppViewSet(viewsets.ModelViewSet):
    queryset = App.objects.all().order_by('-created_at')
    serializer_class = AppSerializer
    permission_classes = [IsAdminOrReadOnly]  # Custom permission class to restrict access
    # Only allow admins to edit or delete, others can only read
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'category'] #searchable fields
