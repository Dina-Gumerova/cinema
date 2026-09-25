from django.shortcuts import render, redirect
from .data import GENRES, MOVIES, LANGUAGES, THEMES


def index(request):
    # ---------- Обработка формы настроек ----------
    if request.method == 'POST':
        theme = request.POST.get('theme', 'dark')
        lang = request.POST.get('language', 'ru')
        response = redirect('films:index')
        response.set_cookie('theme', theme, max_age=60 * 60 * 24 * 365)
        response.set_cookie('lang', lang, max_age=60 * 60 * 24 * 365)
        return response

    # ---------- Что показать ----------
    page = request.GET.get('page', 'home')
    genre = request.GET.get('genre', 'all')

    # ---------- Cookies ----------
    last_genres = request.COOKIES.get('last_genres', '')
    if genre != 'all' and page == 'home':
        last_list = [g for g in last_genres.split(',') if g]
        if genre in last_list:
            last_list.remove(genre)
        last_list.insert(0, genre)
        last_genres = ','.join(last_list[:5])

    history = request.COOKIES.get('history', '')

    # ---------- Данные страницы ----------
    movie = None
    if page == 'detail':
        try:
            movie_id = int(request.GET.get('id', 1))
        except ValueError:
            movie_id = 1
        movie = next((m for m in MOVIES if m['id'] == movie_id), None)

        # обновляем историю
        ids = [i for i in history.split(',') if i]
        if str(movie_id) in ids:
            ids.remove(str(movie_id))
        ids.insert(0, str(movie_id))
        history = ','.join(ids[:10])

    movies = MOVIES if genre == 'all' else [m for m in MOVIES if m['genre'] == genre]

    context = {
        'page': page,
        'genres': GENRES,
        'movies': movies,
        'movie': movie,
        'current_genre': genre,
        'last_genres': [g for g in last_genres.split(',') if g],
        'history': [int(i) for i in history.split(',') if i],
        'themes': THEMES,
        'languages': LANGUAGES,
        'current_theme': request.COOKIES.get('theme', 'dark'),
        'current_lang': request.COOKIES.get('lang', 'ru'),
    }

    response = render(request, 'films/index.html', context)
    response.set_cookie('last_genres', last_genres, max_age=60 * 60 * 24 * 30)
    response.set_cookie('history', history, max_age=60 * 60 * 24 * 30)
    return response