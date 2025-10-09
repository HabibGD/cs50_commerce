from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    pass

class Categori(models.Model):

    name = models.CharField(max_length=60)
    date_ajout = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    

class Post(models.Model):
    title = models.CharField(max_length=60)
    description = models.TextField()
    image = models.ImageField(upload_to='image/')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    category = models.ForeignKey(Categori, on_delete=models.CASCADE, related_name="posts")
    created_at = models.DateTimeField(auto_now_add=True)
    

    def __str__(self):
        return self.title
    
class WatchList(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_list")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="in_watchlists")

    class Meta:
        # pour garder l'unicite
        unique_together = ('user', 'post') 

    def __str__(self):
        return f"{self.user.username} - {self.post.title}"
    
class Bid(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bids")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="in_bid")
    bid = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.post.title
    

class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="commented")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comment")
    content = models.TextField()

    