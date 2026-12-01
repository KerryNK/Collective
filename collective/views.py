from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods


def home(request):
    return render(request, "index.html")


@require_http_methods(["POST"])
def contact(request):
    name = request.POST.get("name", "").strip()
    email = request.POST.get("email", "").strip()
    message = request.POST.get("message", "").strip()

    if not name or not email or not message:
        return JsonResponse(
            {"ok": False, "error": "Name, email, and message are required."},
            status=400,
        )

    # Keep the endpoint ready for email or CRM integration without exposing
    # submitted contact details in the browser response.
    return JsonResponse({"ok": True})