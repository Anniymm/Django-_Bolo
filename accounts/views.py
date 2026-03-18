from django.views.generic import CreateView, UpdateView, DetailView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.urls import reverse_lazy
from .forms import RegisterForm, LoginForm, ProfileForm
from .models import Profile
from django.core.mail import send_mail


class RegisterView(CreateView):
    form_class    = RegisterForm
    template_name = 'accounts/register.html'
    success_url   = reverse_lazy('blog:post_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response


class UserLoginView(LoginView):
    form_class    = LoginForm
    template_name = 'accounts/login.html'


class UserLogoutView(LogoutView):
    pass


class ProfileDetailView(DetailView):
    model               = User
    template_name       = 'accounts/profile_detail.html'
    context_object_name = 'profile_user'
    # romeli useristvis unda machvenos imas veubnebi slugit, rom urlshi modzebnos username da eg aighos
    # path('profile/<str:username>/', ProfileDetailView.as_view(), ...)
    # aq modzebnos da aighos username
    # slugebi საჭიროა იმ შემთხვევაში როცა  url-ში არ იყენებთ აიდის, როგორც წესი აიდით ხდება ყველაფრის დაკავშირება და ძებნა
    # მაგრამ რადგან ურლ-ში იუზერნეიმი გავქვსმ ასე უნდა მივუთითოთ

    slug_field          = 'username'
    slug_url_kwarg      = 'username'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        # in ProfileDetailView.get_context_data
        ctx['posts'] = self.object.post_set.all()  
        return ctx

# mixins- ამატებს სპეციფიკურ ქცევას და გამოიყენება სხვა კლასებთან ერთად (ჯერ იქსინი და მერე კლასი)
# LoginRequiredMixin - authentication checker
# sANAM update-s moitxovs rom shemowmdes aqvs tu ara avtorizacia gavlili
class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model         = Profile
    form_class    = ProfileForm
    template_name = 'accounts/profile_edit.html'

    def get_object(self):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        return profile
    
    def form_valid(self, form):
        response = super().form_valid(form)

        # mailis gagzavna updateis mere
        if self.request.user.email:
            send_mail(
                subject="Profile Updated",
                message=f"Hello {self.request.user.username}, your profile has been updated successfully.",
                from_email=None,  # gamoiyenos DEFAULT_FROM_EMAIL
                recipient_list=[self.request.user.email],
                fail_silently=False,
            )

        return response

    # es aris gadamisamarteba 
    def get_success_url(self):
        return reverse_lazy('accounts:profile_detail', kwargs={'username': self.request.user.username})

        