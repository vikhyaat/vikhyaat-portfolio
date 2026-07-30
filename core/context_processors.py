from .models import Profile


def profile(request):
    """Makes `site_profile` available in every template automatically."""
    return {'site_profile': Profile.objects.first()}
