from django.shortcuts import render, redirect
from .data import GENRES, MOVIES, THEMES

def index(request):
    if request.method == 'POST':
        theme = request.POST.get('theme', 'dark')
        response = redirect('films:index')
        response.set_cookie('theme', theme, max_age=60 * 60 * 24 * 365)
        return response

    genre = request.GET.get('genre', 'all')
    movies = MOVIES if genre == 'all' else [m for m in MOVIES if m['genre'] == genre]

    context = {
        'genres': GENRES,
        'movies': movies,
        'current_genre': genre,
        'themes': THEMES,
        'current_theme': request.COOKIES.get('theme', 'dark'),
    }
    return render(request, 'films/index.html', context)
