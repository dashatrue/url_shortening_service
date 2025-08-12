from django.test import TestCase
import unittest
from rest_framework import status
from rest_framework.test import APIClient
import json

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.client = APIClient()
    def test_method_post(self):
        data = {"original_url": "https://dev.to/ifihan/testing-in-django-26e5"}
        response = self.client.post("/shorten/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_method_get(self):
        post_data = {"original_url": "https://roadmap.sh/projects/url-shortening-service"}
        post_response = self.client.post("/shorten/", post_data, format="json")
        self.assertEqual(post_response.status_code, status.HTTP_201_CREATED)

        post_json = json.loads(post_response.content)
        short_code = post_json["shortCode"]

        get_response = self.client.get(f"/shorten/{short_code}/", format="json")
        get_json = json.loads(get_response.content)
        self.assertEqual(get_response.status_code, status.HTTP_200_OK)
        self.assertEqual(get_json["shortCode"], short_code)

    def test_method_put(self):
        post_data = {"original_url": "https://roadmap.sh/projects/url-shortening-service"}
        post_response = self.client.post("/shorten/", post_data, format="json")
        self.assertEqual(post_response.status_code, status.HTTP_201_CREATED)

        post_json = json.loads(post_response.content)
        short_code = post_json["shortCode"]

        put_data = {"original_url": "https://career.habr.com/journal"}
        put_response = self.client.put(f"/shorten/{short_code}/", put_data, format="json")

        put_json = json.loads(put_response.content)

        self.assertEqual(put_response.status_code, status.HTTP_200_OK)
        self.assertEqual(put_json["shortCode"], short_code)

        get_response = self.client.get(f"/shorten/{short_code}/", format="json")
        get_json = json.loads(get_response.content)
        self.assertEqual(get_json["shortCode"], short_code)