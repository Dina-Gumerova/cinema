from django.contrib.staticfiles import finders
from django.test import Client, SimpleTestCase
from django.urls import reverse

from .data import GENRES, MOVIES


class CinemaTests(SimpleTestCase):
    def setUp(self):
        self.url = reverse("films:index")

    def test_catalog(self):
        response = self.client.get(self.url)
        self.assertTemplateUsed(response, "films/index.html")
        self.assertContains(response, '<article ', count=len(MOVIES))
        self.assertContains(response, 'data-theme="light"')
        self.assertContains(response, "csrfmiddlewaretoken")
        self.assertContains(response, "/static/css/style.css")
        self.assertTrue(finders.find("css/style.css"))
        self.assertTrue(finders.find("images/play.svg"))
        self.assertContains(response, '<img ', count=1)
        self.assertContains(response, '<h1><img src="/static/images/play.svg"')
        for movie in MOVIES:
            self.assertContains(response, movie["title"])
            self.assertContains(response, movie["description"])

    def test_each_genre_and_reset(self):
        for genre in GENRES:
            with self.subTest(genre=genre["name"]):
                slug = genre["slug"]
                response = self.client.post(self.url, {"genre": slug}, follow=True)
                self.assertRedirects(response, self.url)
                self.assertContains(response, f'value="{slug}" aria-pressed="true"')
                for movie in MOVIES:
                    title = f'<h2>{movie["title"]}</h2>'
                    if movie["genre"] == slug:
                        self.assertContains(response, title)
                    else:
                        self.assertNotContains(response, title)
        response = self.client.post(self.url, {"genre": "all"}, follow=True)
        self.assertContains(response, '<article ', count=len(MOVIES))

    def test_preferences_after_reopening(self):
        self.client.post(self.url, {"genre": "comedy"})
        self.client.post(self.url, {"theme": "dark"})
        browser = Client()
        for name in ("cinema_genre", "cinema_theme"):
            cookie = self.client.cookies[name]
            self.assertGreater(int(cookie["max-age"]), 0)
            browser.cookies[name] = cookie.value
        response = browser.get(self.url)
        self.assertContains(response, 'data-theme="dark"')
        self.assertContains(response, "1+1")
        self.assertNotContains(response, "Интерстеллар")
        browser.post(self.url, {"genre": "action"})
        self.assertContains(browser.get(self.url), 'data-theme="dark"')
        browser.post(self.url, {"theme": "light"})
        self.assertContains(browser.get(self.url), 'data-theme="light"')

    def test_invalid_preferences(self):
        self.client.cookies["cinema_theme"] = "unknown"
        response = self.client.get(self.url, {"genre": "unknown"})
        self.assertContains(response, 'data-theme="light"')
        self.assertContains(response, '<article ', count=len(MOVIES))
