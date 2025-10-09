from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path("add", views.add_post, name="add"),
    path('detail/<int:id>', views.post_details, name="details"),
    path('watchlist/toggle/<int:id>', views.toggle_watchlist, name="toggle_watchlist"),
    path("watchlist", views.user_watchlist, name="watchlists"),
    path("closed", views.closed, name="closed"),
    path("categories", views.list_category, name="category"),
    path("categories/<int:id>", views.related_category, name="categories")
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)