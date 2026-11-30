from django.conf import settings
from django.db import models


class History(models.Model):
    IMPORT = 'import'
    EXPORT = 'export'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='histories',
        verbose_name='utilisateur',
    )
    kind = models.CharField(max_length=8, verbose_name='action')
    file_name = models.CharField(max_length=255, verbose_name='fichier')
    detail = models.CharField(max_length=255, blank=True, verbose_name='détail')
    lines = models.PositiveIntegerField(verbose_name='lignes')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='date')

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'historique'
        verbose_name_plural = 'historiques'

    def __str__(self):
        return f'{self.kind} {self.file_name}'
