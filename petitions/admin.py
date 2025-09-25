from django.contrib import admin
from .models import Petition, Vote

@admin.register(Petition)
class PetitionAdmin(admin.ModelAdmin):
    list_display = ['title', 'movie_title', 'creator', 'created_at', 'vote_count']
    list_filter = ['created_at', 'creator']
    search_fields = ['title', 'movie_title', 'description']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ['petition', 'user', 'vote', 'created_at']
    list_filter = ['vote', 'created_at']
    search_fields = ['petition__title', 'user__username']