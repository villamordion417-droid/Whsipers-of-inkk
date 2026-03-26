from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView

from .forms import PostForm, RegisterForm
from .models import Post

class HomeView(ListView):
    model = Post
    template_name = 'ink/home.html'
    context_object_name = 'posts'
    paginate_by = 6

    def get_queryset(self):
        return Post.objects.all()[:6]

class PostListView(ListView):
    model = Post
    template_name = 'ink/post_list.html'
    context_object_name = 'posts'
    paginate_by = 8

class PostDetailView(DetailView):
    model = Post
    template_name = 'ink/post_detail.html'
    context_object_name = 'post'

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'ink/post_form.html'
    success_url = reverse_lazy('ink:post_list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'ink/post_form.html'
    success_url = reverse_lazy('ink:post_list')

    def test_func(self):
        post = self.get_object()
        return post.author == self.request.user

class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = 'ink/post_confirm_delete.html'
    success_url = reverse_lazy('ink:post_list')

    def test_func(self):
        post = self.get_object()
        return post.author == self.request.user

class AboutView(TemplateView):
    template_name = 'ink/about.html'

class CustomLoginView(LoginView):
    template_name = 'ink/login.html'

class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('ink:home')


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('ink:home')
    else:
        form = RegisterForm()
    return render(request, 'ink/register.html', {'form': form})
