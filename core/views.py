# from django.contrib import messages
# from django.shortcuts import redirect, render
# from django.views.decorators.http import require_http_methods

# from .models import Enquiry


# @require_http_methods(["GET", "POST"])
# def home(request):
#     if request.method == "POST":
#         name = request.POST.get("name", "").strip()
#         email = request.POST.get("email", "").strip()
#         phone = request.POST.get("phone", "").strip()
#         service = request.POST.get("service", "").strip()
#         message = request.POST.get("message", "").strip()

#         allowed_services = {choice[0] for choice in Enquiry.SERVICE_CHOICES}
#         if not all([name, email, service, message]) or service not in allowed_services:
#             messages.error(request, "Please complete all required fields and choose a valid service.")
#             return render(request, "core/home.html", status=400)

#         Enquiry.objects.create(
#             name=name,
#             email=email,
#             phone=phone,
#             service=service,
#             message=message,
#         )
#         messages.success(request, "Thank you! Your enquiry has been received. We will contact you soon.")
#         return redirect("home")

#     return render(request, "core/home.html")


from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .forms import EnquiryForm
from django.http import FileResponse
from pathlib import Path
from django.conf import settings

@require_http_methods(["GET", "POST"])
def home(request):

    if request.method == "POST":
        form = EnquiryForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Thank you! Your enquiry has been received."
            )

            return redirect("home")

        messages.error(
            request,
            "Please correct the errors in the form."
        )

    else:
        form = EnquiryForm()

    return render(
        request,
        "core/home.html",
        {"form": form}
    )

def website_development(request):
    return render(request, "core/services/website-development.html")


def ecommerce_solutions(request):
    return render(request, "core/services/ecommerce.html")


def custom_software(request):
    return render(request, "core/services/custom-software.html")


def ai_automation(request):
    return render(request, "core/services/ai-automation.html")


# Portfolio Detail Pages

def school_management(request):
    return render(request, "core/portfolio/school-management.html")


def ecommerce_project(request):
    return render(request, "core/portfolio/ecommerce-store.html")


def business_dashboard(request):
    return render(request, "core/portfolio/business-dashboard.html")

def robots_txt(request):
    robots_file = Path(settings.BASE_DIR) / "static" / "robots.txt"

    return FileResponse(
        open(robots_file, "rb"),
        content_type="text/plain"
    )
def business_demo(request):
    return render(request, "core/business_demo.html")