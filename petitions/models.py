from django.db import models
from django.conf import settings

class Petition(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    movie_title = models.CharField(max_length=100, help_text="The movie title you want to petition for")
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='created_petitions')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.title} - {self.movie_title}"
    
    @property
    def vote_count(self):
        return self.votes.filter(vote=True).count()
    
    @property
    def total_votes(self):
        return self.votes.count()

class Vote(models.Model):
    petition = models.ForeignKey(Petition, on_delete=models.CASCADE, related_name='votes')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    vote = models.BooleanField(default=True)  # True for "yes", False for "no"
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('petition', 'user')  # One vote per user per petition
    
    def __str__(self):
        vote_text = "Yes" if self.vote else "No"
        return f"{self.user.username} voted {vote_text} on {self.petition.title}"