from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Article

# Liste des articles
class ArticleListView(ListView):
    model = Article
    template_name = 'blog/article_list.html'
    context_object_name = 'articles'

# Détail
class ArticleDetailView(DetailView):
    model = Article
    template_name = 'blog/article_detail.html'

# Création
class ArticleCreateView(CreateView):
    model = Article
    fields = ['title', 'content']
    template_name = 'blog/article_form.html'
    success_url = reverse_lazy('article_list')

# Modification
class ArticleUpdateView(UpdateView):
    model = Article
    fields = ['title', 'content']
    template_name = 'blog/article_form.html'
    success_url = reverse_lazy('article_list')

# Suppression
class ArticleDeleteView(DeleteView):
    model = Article
    template_name = 'blog/article_confirm_delete.html'
    success_url = reverse_lazy('article_list')