# from django.views.generic.list import ListView

# from Post_manager.models import Article, Categories


# class HomeView(ListView):

#     model = Article
#     template_name = 'mainON.html'
#     context_object_name = 'articles'
#     paginate_by = 9

#     def get_queryset(self):
#         articles = (
#             Article.objects
#                 .filter(published=True)
#                 .order_by("-article_date", "-pk")
#         )
#         return articles

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)

#         categories_list = Categories.objects.order_by('?')[:10]
#         if categories_list:
#             context['categories_list'] = categories_list

#         context['title'] = 'OHNO!'

#         return context

from django.http import HttpResponse


def home_test(request):
    return HttpResponse("Homepage works")