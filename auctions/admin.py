from django.contrib import admin
from .models import Categori, User, Post, WatchList, Bid, Comment

# Register your models here.

admin.site.register(User)
admin.site.register(Categori)
admin.site.register(Post)
admin.site.register(WatchList)
admin.site.register(Bid)
admin.site.register(Comment)
