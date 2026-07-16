from django.shortcuts import render , redirect
from .models import CustomUser
from .forms import CustomUserForm , CustomUserEditForm , CustomUserLoginForm
from django.views.generic import TemplateView , FormView , DetailView , UpdateView
from django.urls import reverse_lazy
from django.views import View
from django.contrib.auth import authenticate , login , logout
# Create your views here.


class Home(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_authenticated"] = self.request.user.is_authenticated
        context['username'] = self.request.user.username
        return context
    
class UserRegister(FormView):
    form_class = CustomUserForm
    template_name = 'create.html'
    success_url = reverse_lazy('detail')


    def form_valid(self, form):
        username = form.cleaned_data['username']
        email = form.cleaned_data['email']
        first_name = form.cleaned_data['first_name']
        last_name = form.cleaned_data['last_name']
        phone_number = form.cleaned_data['phone_number']
        birth_date = form.cleaned_data['birth_date']
        profile_image = form.cleaned_data['profile_image']
        bio = form.cleaned_data['bio']
        password = form.cleaned_data['password']
        self.created_user = CustomUser.objects.create_user(username = username , email= email , first_name = first_name , last_name = last_name , phone_number = phone_number , birth_date = birth_date , profile_image = profile_image , bio = bio , password=password)

        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('detail' , kwargs = {'pk' : self.created_user.pk })
    

class UserLogin(View):
    def get(self , request):
        form = CustomUserLoginForm()
        return render(request , 'login.html' , {'form' : form})
    
    def post(self , request):
        form = CustomUserLoginForm(self.request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(username = username , password = password)
            return redirect('detail' , pk=user.pk)
        else:
            form.add_error(None , 'Invalide creds')
        
        return render(request , 'login.html' , {'form' : form})
    

class UserDetailView(DetailView):
    model = CustomUser
    template_name = "detail.html"
    context_object_name = "object"



class UserUpdateView(UpdateView):
    model = CustomUser
    form_class = CustomUserEditForm
    template_name = "update.html"
    
    def get_success_url(self):
        return reverse_lazy('detail', kwargs={'pk': self.object.pk})
    

class LogoutView(View):
    def post(self , request):
        logout(request)
        return redirect('home')


