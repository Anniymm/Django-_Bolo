from django.apps import AppConfig


class BlogConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'blog'

    # im shemtxvevashi tu signals.py gaqvt calke da ar giweriat modelebshi 
    def ready(self):
        import blog.signals