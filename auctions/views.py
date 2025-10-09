from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseRedirect
from django.contrib import messages
from django.db.models import Max


from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Post, WatchList, Bid, Comment, Categori



from .models import User
from .forms import PostForm, BidForm, CommentForm

def index(request):
    return render(request, "auctions/index.html", {
        "posts": Post.objects.filter(is_active=True)
    })


@login_required
def add_post(request):
    form = PostForm()
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user
            form.save()
            return redirect('index')
        
    return render(request, "auctions/add.html", {
        "form": form
    })



def post_details(request, id):
    post = get_object_or_404(Post, pk=id)
    bids = Bid.objects.filter(post=post)
    comments = Comment.objects.filter(post=post) 
    current_bid = post.in_bid.all()
    last_bid = Bid.objects.filter(post=post).order_by('-created_at').first()

    max_bid = current_bid.aggregate(Max('bid'))['bid__max']

    winner = None
    is_winner = False

    if max_bid:
        hights_bid = bids.filter(bid=max_bid).first()
        if hights_bid:
            winner = hights_bid.user

    if not post.is_active and request.user.is_authenticated and winner == request.user:
        is_winner = True

    form = BidForm()
    cmt_form = CommentForm()
    in_watchlist = False

    if request.user.is_authenticated:
        in_watchlist = WatchList.objects.filter(user=request.user, post=post).exists()

        if request.method == "POST" and 'close_auction' in request.POST:
            if request.user == post.owner:
                post.is_active = False
                post.save()
                messages.success(request, f"Auction closed successfully!")
                if last_bid is not None:
                    messages.success(request, f" {last_bid.user.username} Is the Winner")
                return redirect('details', post.id)
            else:
                messages.error(request, "You are not allowed to close this auction.")
                return redirect('details', post.id)

        if request.method == "POST" and 'comment' in request.POST:
            cmt_form = CommentForm(request.POST)
            if cmt_form.is_valid():
                
                content = cmt_form.save(commit=False)
                content.user = request.user
                content.post = post

                content.save()

                return redirect('details', post.id)


        if request.method == "POST":
            form = BidForm(request.POST)
            if form.is_valid():
                new_bid = form.save(commit=False)
                new_bid.user = request.user
                new_bid.post = post

                if new_bid.user == post.owner:
                    messages.error(request, "You cannot bid on your own listing.")
                    return redirect('details', post.id)

                if new_bid.bid < post.price:
                    messages.error(request ,'Your bid must be at least equal to the starting price.')
                    return redirect('details', post.id)
                
                for bid in current_bid:
                    if new_bid.bid <= bid.bid:
                        messages.error(request ,'Your bid must be higher than the current highest bid.')
                        return redirect('details', post.id)
                    
                max_bid = new_bid.bid
                
                form.save()
                


                return redirect('details', post.id)
            
    
    return render(request, "auctions/details.html", {
            "post": post,
            "in_watchlist": in_watchlist,
            "form":form,
            "current_bid": max_bid,
            "last_bid": last_bid,
            "winner": winner,
            "is_winner": is_winner,
            "comments": comments,
            "cmt_form": cmt_form  
        })




def list_category(request):
    return render(request, "auctions/categories.html", {
        "categories": Categori.objects.all()
    })

def related_category(request, id):
    categori = get_object_or_404(Categori, pk=id)
    posts = Post.objects.filter(category=categori)

    return render(request, "auctions/index.html", {
        "posts": posts
    })

    


    



def closed(request):

    posts = Post.objects.filter(is_active=False)
    
    return render(request, "auctions/closed.html", {
        "closeds": posts
    })



@login_required
def toggle_watchlist(request, id):
    post = get_object_or_404(Post, pk=id)

    if request.user == post.owner:
        messages.error(request, "You cannot add your own listing to your watchlist.")
        return redirect('details', post.id)

    watch_item, created = WatchList.objects.get_or_create(user=request.user, post=post)

    if not created:
        watch_item.delete()
    
    return redirect('details', id=post.id)




@login_required
def user_watchlist(request):
    posts = Post.objects.filter(in_watchlists__user=request.user)

    return render(request, "auctions/watchlist.html", {
        "posts": posts
    })








# Authentication functions

def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")
