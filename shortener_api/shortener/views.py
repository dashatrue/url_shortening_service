from django.shortcuts import redirect, get_object_or_404
import string, random, json
from .models import ShortURL
from django.http import JsonResponse, HttpResponse, HttpResponseNotAllowed
from rest_framework.decorators import api_view

def generate_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=length))

@api_view(['GET','POST', 'PUT', 'DELETE'])
def short_url(request, short_code=None):
    if request.method == 'POST' and short_code is None:
        original_url = request.data.get('original_url')

        short_code = generate_code()
        while ShortURL.objects.filter(short_code=short_code).exists():
            short_code = generate_code()

        url_obj = ShortURL.objects.create(original_url=original_url, short_code=short_code)

        return JsonResponse({
            "id": str(url_obj.id),
            "url": url_obj.original_url,
            "shortCode": url_obj.short_code},
        status=201
        )

    elif request.method == 'GET' and short_code:
        url_obj = ShortURL.objects.get(short_code=short_code)
        return JsonResponse({
            "id": str(url_obj.id),
            "url": url_obj.original_url,
            "shortCode": url_obj.short_code
        }, status=200)

    elif request.method == 'PUT' and short_code:
        try:
            body = json.loads(request.body)
            new_original_url = body['original_url']
        except (json.JSONDecodeError, KeyError):
            return JsonResponse({"error": "Invalid JSON body"}, status=400)

        url_obj = get_object_or_404(ShortURL, short_code=short_code)
        url_obj.original_url = new_original_url
        url_obj.save()
        return JsonResponse({
            "id": str(url_obj.id),
            "url": url_obj.original_url,
            "shortCode": url_obj.short_code
        }, status=200)

    elif request.method == 'DELETE' and short_code:
        url_obj = get_object_or_404(ShortURL, short_code=short_code)
        url_obj.delete()
        return HttpResponse(status=204)

    return HttpResponseNotAllowed(['POST', 'GET', 'PUT', 'DELETE'])

def redirect_url(request, short_code):
    short_url = get_object_or_404(ShortURL, short_code=short_code)
    short_url.clicks += 1
    short_url.save()
    return redirect(short_url.original_url)

def get_stats(request, short_code):
    url_obj = get_object_or_404(ShortURL, short_code=short_code)
    return JsonResponse({
        "id": str(url_obj.id),
        "url": url_obj.original_url,
        "shortCode": url_obj.short_code,
        "clicks": url_obj.clicks
    }, status=200)
