def user_settings(request):
    return {
        'theme': request.COOKIES.get('theme', 'dark'),
        'lang': request.COOKIES.get('lang', 'ru'),
    }