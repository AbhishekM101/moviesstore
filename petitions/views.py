from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from .models import Petition, Vote
from .forms import PetitionForm

def petition_list(request):
    """Display all petitions with vote counts"""
    petitions = Petition.objects.annotate(
        yes_votes_count=Count('votes', filter=Q(votes__vote=True)),
        total_votes_count=Count('votes')
    ).order_by('-created_at')
    
    template_data = {
        "title": "Movie Petitions",
        "petitions": petitions,
    }
    return render(request, "petitions/list.html", {"template_data": template_data})

@login_required
def create_petition(request):
    """Create a new petition"""
    template_data = {"title": "Create Petition"}
    
    if request.method == "POST":
        form = PetitionForm(request.POST)
        if form.is_valid():
            petition = form.save(commit=False)
            petition.creator = request.user
            petition.save()
            messages.success(request, "Petition created successfully!")
            return redirect("petitions.list")
    else:
        form = PetitionForm()
    
    template_data["form"] = form
    return render(request, "petitions/create.html", {"template_data": template_data})

@login_required
def vote_petition(request, petition_id):
    """Vote on a petition"""
    petition = get_object_or_404(Petition, id=petition_id)
    
    # Check if user already voted
    existing_vote = Vote.objects.filter(petition=petition, user=request.user).first()
    
    if request.method == "POST":
        vote_value = request.POST.get('vote') == 'yes'
        
        if existing_vote:
            # Update existing vote
            existing_vote.vote = vote_value
            existing_vote.save()
            messages.success(request, f"Your vote has been updated to {'Yes' if vote_value else 'No'}")
        else:
            # Create new vote
            Vote.objects.create(petition=petition, user=request.user, vote=vote_value)
            messages.success(request, f"Thank you for voting {'Yes' if vote_value else 'No'}!")
        
        return redirect("petitions.list")
    
    template_data = {
        "title": f"Vote on {petition.title}",
        "petition": petition,
        "existing_vote": existing_vote,
    }
    return render(request, "petitions/vote.html", {"template_data": template_data})

def petition_detail(request, petition_id):
    """View petition details"""
    petition = get_object_or_404(Petition, id=petition_id)
    
    # Get vote statistics
    yes_votes = petition.votes.filter(vote=True).count()
    no_votes = petition.votes.filter(vote=False).count()
    total_votes = petition.votes.count()
    
    # Check if current user has voted
    user_vote = None
    if request.user.is_authenticated:
        user_vote = petition.votes.filter(user=request.user).first()
    
    template_data = {
        "title": petition.title,
        "petition": petition,
        "yes_votes": yes_votes,
        "no_votes": no_votes,
        "total_votes": total_votes,
        "user_vote": user_vote,
    }
    return render(request, "petitions/detail.html", {"template_data": template_data})