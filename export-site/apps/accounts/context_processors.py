from .models import UserProfile


def user_credits(request):
    if not request.user.is_authenticated:
        return {}
    try:
        credits = request.user.profile.credits
    except UserProfile.DoesNotExist:
        credits = 0
    return {'user_credits': credits}
