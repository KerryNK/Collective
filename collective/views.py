from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods


def home(request):
    return render(request, "index.html")


def spaces(request):
    return render(request, "section_page.html", {
        "page_key": "spaces",
        "page_kicker": "Our spaces",
        "page_title": "Creative spaces for connection.",
        "page_description": "Kaelõa Collective brings people together through spaces for self-care, sound, shared food and community.",
        "page_note": "Each space is developed with care, thoughtful planning and attention to the people who make it feel welcoming.",
        "page_items": [
            {"number": "01 / STUDIO & CO.", "title": "Care and restoration", "description": "A calm setting for personal care, scent rituals and wellness experiences designed to support everyday restoration."},
            {"number": "02 / SOUNDSPACE", "title": "Sound and listening", "description": "Intimate acoustic sessions, listening experiences and creative gatherings shaped around sound."},
            {"number": "03 / TABLE", "title": "Food and community", "description": "Shared meals and culinary experiences that make room for conversation, creativity and connection."},
        ],
    })


def gatherings(request):
    return render(request, "section_page.html", {
        "page_key": "gatherings",
        "page_kicker": "Come together",
        "page_title": "Upcoming experiences",
        "page_description": "We are planning thoughtful experiences rooted in culture, creativity and connection.",
    })


def roadmap(request):
    return render(request, "section_page.html", {
        "page_key": "roadmap",
        "page_kicker": "What is taking shape",
        "page_title": "A creative community, growing with care.",
        "page_description": "We are exploring new ways to bring people together through creative spaces and shared experiences.",
        "page_note": "These ideas are in development. We will share more as plans are confirmed.",
        "page_items": [
            {"number": "01 / CREATIVE TECHNOLOGY", "title": "Ideas and digital creativity", "description": "A welcoming place to explore creative technology, learn together and share ideas."},
            {"number": "02 / MOTORSPORT & CRAFT", "title": "Design and making", "description": "A community space for automotive culture, hands-on craft and the stories behind great design."},
            {"number": "03 / FASHION & TEXTILES", "title": "Cloth, culture and expression", "description": "Celebrating East African textiles, artisan skills and contemporary creative expression."},
            {"number": "04 / ART & INSTALLATION", "title": "Art in shared spaces", "description": "A setting for visual art, photography and installations by local and regional creatives."},
            {"number": "05 / TRAVEL & RETREATS", "title": "Time to explore", "description": "Thoughtful journeys and retreat experiences shaped around rest, place and creative practice."},
        ],
    })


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