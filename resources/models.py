from django.db import models
from django.core.validators import FileExtensionValidator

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
    cover_image = models.ImageField(upload_to='material_covers/', blank=True, null=True)
    pdf_file = models.FileField(
        upload_to='material_pdfs/', 
        blank=True, 
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])]
    )
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='materials')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title