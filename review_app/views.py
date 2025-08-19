from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Movie, Review, Genre
from .serializers import MovieSerializer, ReviewSerializer, GenreSerializer
from django.shortcuts import render
import requests

class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    filter_backends = [SearchFilter]
    search_fields = ['title', 'actors']

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['movie', 'rating', 'reviewer']
    ordering_fields = ['rating', 'created_at']

class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer

def movie_list_view(request):
    api_url = request.build_absolute_uri('/api/movies/')
    params = {
        'search': request.GET.get('search', ''),
        'limit': request.GET.get('limit', 10),
        'offset': request.GET.get('offset', 0),
    }
    
    try:
        response = requests.get(api_url, params=params)
        response.raise_for_status()
        movies_data = response.json()
    except requests.exceptions.RequestException as e:
        movies_data = {'results': [], 'count': 0, 'next': None, 'previous': None}
        print(f"Error fetching data from API: {e}")

    return render(request, 'movie_list.html', {'movies_data': movies_data})

def review_list_view(request):
    api_url = request.build_absolute_uri('/api/reviews/')
    params = {
        'movie': request.GET.get('movie', ''),
        'rating': request.GET.get('rating', ''),
        'reviewer': request.GET.get('reviewer', ''),
        'ordering': request.GET.get('ordering', ''),
    }

    try:
        response = requests.get(api_url, params=params)
        response.raise_for_status()
        reviews_data = response.json()
    except requests.exceptions.RequestException as e:
        reviews_data = {'results': [], 'count': 0, 'next': None, 'previous': None}
        print(f"Error fetching data from API: {e}")

    return render(request, 'review_list.html', {'reviews_data': reviews_data})