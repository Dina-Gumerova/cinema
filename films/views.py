from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .data import GENRES, MOVIES, THEMES


def catalog(genre, theme):
    names = {item["slug"]: item["name"] for item in GENRES}
    movies = [
        {**movie, "genre_name": names[movie["genre"]]}
        for movie in MOVIES if genre == "all" or movie["genre"] == genre
    ]
    return {
        "genres": GENRES, "movies": movies,
        "current_genre": genre, "current_theme": theme,
    }


@require_http_methods(["GET", "POST"])
def index(request):
    genre = request.GET.get("genre", request.COOKIES.get("cinema_genre"))
    theme = request.COOKIES.get("cinema_theme")
    if request.method == "POST":
        genre = request.POST.get("genre", genre)
        theme = request.POST.get("theme", theme)

    if genre not in [item["slug"] for item in GENRES]:
        genre = "all"
    if theme not in [item["code"] for item in THEMES]:
        theme = "light"

    if request.method == "POST":
        response = redirect("films:index")
        for key, value in [("cinema_genre", genre), ("cinema_theme", theme)]:
            response.set_cookie(key, value, max_age=365 * 86400, httponly=True, samesite="Lax")
        return response

    return render(request, "films/index.html", catalog(genre, theme))
