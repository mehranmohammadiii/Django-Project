from django.shortcuts import render
from django.views.generic.base import TemplateView
from django.views.generic.base import RedirectView
# ---------------------------------------------------------------
class HomePageView(TemplateView):

    template_name = "index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # context["latest_articles"] = Article.objects.all()[:5]
        context["name"] = 'mehran mohammadi'
        return context

# ---------------------------------------------------------------
class TestRedirectView(RedirectView):
    # permanent = False
    # query_string = True
    url = 'https://www.djangoproject.com/'
    # pattern_name = "article-detail"
# ---------------------------------------------------------------
