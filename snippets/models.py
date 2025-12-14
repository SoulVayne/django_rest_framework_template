from django.db import models

# Create your models here.

class Snippet(models.Model):
    title = models.CharField(max_length=100, blank=True, default='')
    code = models.TextField()
    linenos = models.BooleanField(default=False)
    language = models.CharField(max_length=100, default='python')
    style = models.CharField(max_length=100, default='friendly')

    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
