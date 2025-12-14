from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Product
from django.http import HttpResponse
from django.shortcuts import redirect
import random

TITLES = [
    "Таємний сад", "Маленький принц", "Гаррі Поттер", "Майстер і Маргарита",
    "1984", "Фундація", "Дюна", "Кобзар", "Старий і море", "Атлант розправив плечі",
    "Мистецтво війни", "Тигролови", "Лісова пісня", "Енеїда", "Чорний ворон"
]
AUTHORS = [
    "Френсіс Бернетт", "Антуан де Сент-Екзюпері", "Дж. К. Ролінґ", "Михайло Булгаков",
    "Джордж Орвелл", "Айзек Азімов", "Френк Герберт", "Тарас Шевченко",
    "Ернест Гемінґвей", "Айн Ренд", "Сунь-цзи", "Іван Багряний",
    "Леся Українка", "Іван Котляревський", "Василь Шкляр"
]
GENRES = ["Фентезі", "Антиутопія", "Наукова фантастика", "Поезія", "Роман", "Історія", "Детектив", "Містика"]

class ProductListView(ListView):
    model = Product
    template_name = 'books/product_list.html'
    context_object_name = 'products'
    ordering = ['id']

class ProductDetailView(DetailView):
    model = Product
    template_name = 'books/product_detail.html'
    context_object_name = 'product'

class ProductCreateView(CreateView):
    model = Product
    template_name = 'books/product_form.html'
    fields = ['title', 'author', 'year', 'genre', 'price']
    success_url = reverse_lazy('product_list')

class ProductUpdateView(UpdateView):
    model = Product
    template_name = 'books/product_form.html'
    fields = ['title', 'author', 'year', 'genre', 'price']
    success_url = reverse_lazy('product_list')

class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'books/product_confirm_delete.html'
    success_url = reverse_lazy('product_list')
    context_object_name = 'product'

def home(request):
    return HttpResponse("""
    <h1>Система управління складом книг</h1>
    <ul>
        <li><a href="/products/">Переглянути всі книги</a></li>
        <li><a href="/products/new/">Додати нову книгу вручну</a></li>
        <li><a href="/replenish/5/">Додати 5 випадкових книг</a></li>
    </ul>
    """)

def replenish(request, count):
    if count <= 0 or count > 100:
        return HttpResponse("Помилка: кількість має бути від 1 до 100")
    
    added = 0
    for _ in range(count):
        Product.objects.create(
            title=random.choice(TITLES),
            author=random.choice(AUTHORS),
            year=random.randint(1800, 2025),
            genre=random.choice(GENRES),
            price=round(random.uniform(99.99, 799.99), 2)
        )
        added += 1
    
    return redirect('product_list')  






