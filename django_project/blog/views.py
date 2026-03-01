from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.db.models import Q
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import Post, Category, Comment


# ==================== HOME & LIST VIEWS ====================

def home(request):
    # Get all posts with search and category filtering
    posts = Post.objects.filter(is_published=True)
    
    # Search functionality
    search_query = request.GET.get('q')
    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query) | 
            Q(content__icontains=search_query)
        )
    
    # Category filtering
    category_slug = request.GET.get('category')
    if category_slug:
        posts = posts.filter(category__slug=category_slug)
    
    # Get categories for filter dropdown
    categories = Category.objects.all()
    
    # Pagination
    paginator = Paginator(posts, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'posts': page_obj,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_slug
    }
    return render(request, 'blog/home.html', context)

class PostListView(ListView):
    model = Post
    template_name= 'blog/home.html'
    context_object_name = 'posts'
    ordering = ['-date_posted'] 
    paginate_by = 3

class UserPostListView(ListView):
    model = Post
    template_name= 'blog/user_posts.html'
    context_object_name = 'posts'
    paginate_by = 3

    def get_queryset(self):
        user = get_object_or_404(User, username = self.kwargs.get('username'))
        return Post.objects.filter(author=user).order_by('-date_posted')


# ==================== CATEGORY VIEWS ====================

class CategoryListView(ListView):
    model = Category
    template_name = 'blog/category_list.html'
    context_object_name = 'categories'


def category_posts(request, slug):
    category = get_object_or_404(Category, slug=slug)
    posts = Post.objects.filter(category=category, is_published=True)
    categories = Category.objects.all()
    
    paginator = Paginator(posts, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'category': category,
        'posts': page_obj,
        'categories': categories
    }
    return render(request, 'blog/category_posts.html', context)


# ==================== POST DETAIL VIEW ====================

class PostDetailView(DetailView):
    model = Post
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        post = self.get_object()
        # Increment views count
        post.views_count += 1
        post.save(update_fields=['views_count'])
        
        # Get comments
        context['comments'] = post.comments.filter(is_approved=True)
        context['categories'] = Category.objects.all()
        
        # Check if user has liked this post
        if self.request.user.is_authenticated:
            context['user_has_liked'] = post.likes.filter(id=self.request.user.id).exists()
        
        return context


# ==================== POST CRUD VIEWS ====================

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    fields = ['title', 'content', 'category', 'is_published']

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    fields = ['title', 'content', 'category', 'is_published']

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def test_func(self):
        post = self.get_object()
        if self.request.user == post.author:
            return True
        else:
            return False

class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    success_url = '/'

    def test_func(self):
        post = self.get_object()
        if self.request.user == post.author:
            return True
        else:
            return False


# ==================== COMMENT VIEWS ====================

@login_required
def comment_create(request, pk):
    """Create a new comment on a post"""
    post = get_object_or_404(Post, pk=pk)
    
    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            Comment.objects.create(
                post=post,
                author=request.user,
                content=content
            )
            messages.success(request, 'Comment added successfully!')
        else:
            messages.error(request, 'Comment cannot be empty!')
    
    return redirect('post-detail', pk=pk)


@login_required
def comment_delete(request, pk):
    """Delete a comment"""
    comment = get_object_or_404(Comment, pk=pk)
    
    # Only comment author or post author can delete
    if request.user == comment.author or request.user == comment.post.author:
        post_pk = comment.post.pk
        comment.delete()
        messages.success(request, 'Comment deleted!')
        return redirect('post-detail', pk=post_pk)
    else:
        messages.error(request, 'You are not authorized to delete this comment!')
        return redirect('post-detail', pk=pk)


# ==================== LIKE VIEWS ====================

@login_required
def like_post(request, pk):
    """Toggle like/unlike on a post"""
    post = get_object_or_404(Post, pk=pk)
    
    if request.user in post.likes.all():
        post.likes.remove(request.user)
        post.likes_count = max(0, post.likes_count - 1)
        messages.success(request, 'You unliked this post!')
    else:
        post.likes.add(request.user)
        post.likes_count += 1
        messages.success(request, 'You liked this post!')
    
    post.save(update_fields=['likes_count'])
    
    # Redirect back to the referring page
    return HttpResponseRedirect(request.META.get('HTTP_REFERER', reverse('post-detail', kwargs={'pk': pk})))


# ==================== SEARCH VIEW ====================

def search(request):
    """Dedicated search page"""
    query = request.GET.get('q')
    posts = []
    
    if query:
        posts = Post.objects.filter(
            Q(title__icontains=query) | 
            Q(content__icontains=query),
            is_published=True
        )
    
    paginator = Paginator(posts, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'query': query,
        'posts': page_obj,
        'categories': Category.objects.all()
    }
    return render(request, 'blog/search.html', context)


# ==================== ABOUT VIEW ====================

def about(request):
    categories = Category.objects.all()
    return render(request, 'blog/about.html', {'categories': categories})


