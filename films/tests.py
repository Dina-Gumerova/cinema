from django.test import TestCase


class FilmsViewsTests(TestCase):
    def test_home(self):
        r = self.client.get('/')
        self.assertEqual(r.status_code, 200)

    def test_genre_filter(self):
        r = self.client.get('/?genre=action')
        self.assertEqual(r.status_code, 200)

    def test_detail(self):
        r = self.client.get('/?page=detail&id=1')
        self.assertEqual(r.status_code, 200)

    def test_settings_set_cookie(self):
        r = self.client.post('/', {'theme': 'light', 'language': 'en'})
        self.assertEqual(r.cookies['theme'].value, 'light')
        self.assertEqual(r.cookies['lang'].value, 'en')