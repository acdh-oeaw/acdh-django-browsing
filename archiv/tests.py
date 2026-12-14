from django.apps import apps
from django.contrib.auth.models import User
from django.test import Client, TestCase

from archiv.models import Person

MODELS = list(apps.all_models["archiv"].values())
USER = {"username": "testuser", "password": "somepassword"}
client = Client()


class EntitiesTestCase(TestCase):
    fixtures = [
        "data.json",
    ]

    def setUp(self):
        User.objects.create_user(**USER)

    def test_001_smoke(self):
        self.assertTrue(1 + 1, 2)

    def test_002_smokey(self):
        self.assertTrue(Person.objects.all())

    def test_003_list_views(self):
        for x in MODELS:
            try:
                url = x.get_listview_url()
            except AttributeError:
                url = False
            if url:
                response = client.get(url)
                self.assertEqual(response.status_code, 200)

    def test_person_list_initial_columns(self):
        response = self.client.get(Person.get_listview_url())

        self.assertEqual(set(response.context["table"].columns.names()), {"id", "name"})

    def test_person_list_excludes_configured_columns(self):
        response = self.client.get(Person.get_listview_url())

        self.assertNotIn("place_of_birth", response.context["togglable_colums"])

    def test_003_detail_views(self):
        for x in MODELS:
            item = x.objects.first()
            try:
                url = item.get_absolute_url()
            except AttributeError:
                url = False
            if url:
                response = client.get(url, {"pk": item.id})
                self.assertEqual(response.status_code, 200)

    def test_004_edit_views(self):
        for x in MODELS:
            item = x.objects.first()
            try:
                url = item.get_edit_url()
            except AttributeError:
                url = False
            if url:
                response = client.get(url, {"pk": item.id})
                self.assertEqual(response.status_code, 200)

    def test_005_create_views(self):
        for x in MODELS:
            try:
                url = x.get_createview_url()
            except AttributeError:
                url = False
            if url:
                response = client.get(url)
                self.assertEqual(response.status_code, 200)
