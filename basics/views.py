from django.shortcuts import render
from django.views import View
from django.http import HttpResponse
from django.views.generic import TemplateView, ListView
from datetime import datetime
from .models import Book

# Create your views here.
# class HelloView(View):

#     def get(self, request):
#         return render(request, 'basics/index.html')

#     def post(self, request):
#         ism = request.POST.get('ism')
#         return render(request, 'basics/result.html', {'ism': ism})
    



# class HomePageView(TemplateView):
#     template_name = 'basics/home.html'

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context['page_title'] = 'Welcome Home!'
#         context['time_message'] = datetime.now()
#         return context




class BookListView(ListView):
    model = Book
    template_name = 'basics/list.html'
    context_object_name = 'books'
    ordering = ['published_date']


    


class BookListFilterView(ListView):
    model = Book
    template_name = 'basics/author.html'
    context_object_name = 'books'
    ordering = ['published_date']


    
    def get_queryset(self):
        queryset =  super().get_queryset()
        author = self.request.GET.get('author')
        if author:
            queryset = queryset.filter(author__icontains=author)
        return queryset