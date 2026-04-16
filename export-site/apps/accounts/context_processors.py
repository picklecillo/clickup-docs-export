from django.conf import settings

from .models import UserProfile


def google_analytics(request):
    return {'ga_measurement_id': settings.GOOGLE_ANALYTICS_ID}


def user_credits(request):
    if not request.user.is_authenticated:
        return {}
    try:
        credits = request.user.profile.credits
    except UserProfile.DoesNotExist:
        credits = 0
    return {'user_credits': credits}
