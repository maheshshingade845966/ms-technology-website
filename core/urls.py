from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("demo/", views.business_demo, name="business_demo"),

    path(
        "services/website-development/",
        views.website_development,
        name="website_development"
    ),

    path(
        "services/ecommerce/",
        views.ecommerce_solutions,
        name="ecommerce"
    ),

    path(
        "services/custom-software/",
        views.custom_software,
        name="custom_software"
    ),

    path(
        "services/ai-automation/",
        views.ai_automation,
        name="ai_automation"
    ),
    
    # Portfolio Pages
    path("portfolio/school-management/", views.school_management, name="school_management"),
    path("portfolio/ecommerce-store/", views.ecommerce_project, name="ecommerce_project"),
    path("portfolio/business-dashboard/", views.business_dashboard, name="business_dashboard"),
    
    path("robots.txt", views.robots_txt, name="robots_txt"),
]
