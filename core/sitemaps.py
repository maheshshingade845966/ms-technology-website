
from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.8

    def items(self):
        return [
            "home",
            "website_development",
            "ecommerce",
            "custom_software",
            "ai_automation",
            "school_management",
            "ecommerce_project",
            "business_dashboard",
        ]

    def location(self, item):
        return reverse(item)
