import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from summarizer import summarize_text


def home(request):
    return render(request, "summaryapi/index.html")


@csrf_exempt
def summarize(request):
    if request.method != "POST":
        return JsonResponse({"error": "Only POST requests are allowed."}, status=405)

    try:
        data = json.loads(request.body or b"{}")
    except json.JSONDecodeError:
        return JsonResponse({"error": "Request body must be valid JSON."}, status=400)

    text = data.get("text", "")
    if not isinstance(text, str) or not text.strip():
        return JsonResponse({"error": "Input text cannot be empty."}, status=400)

    words = text.split()
    if len(words) < 200:
        return JsonResponse({"error": "Input text must contain at least 200 words."}, status=400)
    if len(words) > 1000:
        return JsonResponse({"error": "Input text must contain no more than 1000 words."}, status=400)

    summary = summarize_text(text)
    return JsonResponse({"summary": summary})
