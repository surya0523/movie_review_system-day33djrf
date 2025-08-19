from rest_framework.routers import DefaultRouter
from .views import MovieViewSet, ReviewViewSet, GenreViewSet, movie_list_view, review_list_view
from django.urls import path, include

router = DefaultRouter()
router.register(r'movies', MovieViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'genres', GenreViewSet)

urlpatterns = [
    path('api/', include(router.urls)), # API endpoints are under /api/
    path('', movie_list_view, name='movie_list'), # The root URL shows the movie list
    path('reviews/', review_list_view, name='review_list'), # The reviews page
]