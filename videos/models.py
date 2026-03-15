import uuid
from django.db import models
from django.contrib.auth.models import User


class Video(models.Model):
    class ProcessingStatus(models.TextChoices):
        PENDING = 'PENDING' , 'Pending'
        PROCESSING = 'PROCESSING', 'Processing'
        COMPLETED = 'COMPLETED', 'Completed'
        FAILED = 'FAILED' , 'Failed'

    id= models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    uploader = models.ForeignKey(User, on_delete = models.CASCADE,related_name='videos')


#metadata for the videos
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)

#pointer to our minio storage bucket
    raw_video_path = models.CharField(max_length=500, blank=True, null=True)
    hls_playlist_path = models.CharField(max_length=500, blank=True, null=True)

#state management, status of the videos
    status = models.CharField(
        max_length=20, 
        choices=ProcessingStatus.choices, 
        default=ProcessingStatus.PENDING
    )

#timestamp of when the video is uploaded or updated
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

#getting the title of the video
    def __str__(self):
        return f"{self.title} ({self.status})"
