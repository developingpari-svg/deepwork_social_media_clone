from django.db import models
from django.conf import settings
class Post(models.Model):
    POST_SECTOR = [
        ('ED','education'),
        ('NE','news'),
        ('GA','game'),
        ('WO','work')
    ]
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()
    sector = models.CharField(max_length=2, choices=POST_SECTOR, default='NE')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
