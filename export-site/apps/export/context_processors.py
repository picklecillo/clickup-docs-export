from django.conf import settings


def google_analytics(request):
    return {"ga_measurement_id": settings.GOOGLE_ANALYTICS_ID}
