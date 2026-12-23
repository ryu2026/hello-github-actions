from django.views_generic import TemplateView

class Hello(TemplateView):
    template_name = 'home.html'
