from django.db import models
from django.core.validators import FileExtensionValidator
from django.core.exceptions import ValidationError

def validate_file_size(file):
    limit_mb = 1
    if file.size > limit_mb*1024 *1024:
        raise ValidationError(f'File size must not exceed {limit_mb}MB. Your file is {file.size / (1024 * 1024):.2f}MB.')

# Create your models here.
class MediaFile(models.Model):
    title = models.CharField(max_length=200)
    file = models.FileField(
        upload_to="uploads/",
        validators=[
            FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'gif']),
            # validate_file_size
        ]
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-uploaded_at']
        
