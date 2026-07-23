from django.db import models
from django.utils.translation import gettext_lazy as _

class Article(models.Model):
    title = models.CharField(_("titre"), max_length=100)
    content = models.TextField(_("conenu"))

    class Meta:
        verbose_name = _("article")
        verbose_name_plural = _("articles")


