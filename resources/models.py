from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, help_text="FontAwesome icon class (e.g., fa-book)")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"

class Material(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    file = models.FileField(upload_to='academic_materials/')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='materials')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title