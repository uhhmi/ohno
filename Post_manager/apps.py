from django.apps import AppConfig
from django.db.models.signals import post_delete, post_migrate, pre_save


class PostManagerConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'Post_manager'

    def ready(self):
        from Post_manager import signals

        from .models import Article

        pre_save.connect(signals.build_slug, sender=Article, weak=False)
        # pre_save.connect(signals.build_poster_id, sender=Article, weak=False)

        post_delete.connect(signals.delete_image, sender=Article, weak=False)
        post_migrate.connect(signals.ensure_default_category, sender=self, weak=False)
