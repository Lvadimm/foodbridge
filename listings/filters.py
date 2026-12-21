from django.db.models import Q
from django.utils import timezone

from .models import Listing


def available_listings(now=None):
    """Listings a recipient could still collect: available and not past the deadline."""
    now = now or timezone.now()
    return Listing.objects.filter(
        status=Listing.Status.AVAILABLE, collection_deadline__gt=now
    ).select_related("donor")


def search_listings(queryset, keyword="", area="", category="", deadline_before=None):
    keyword = keyword.strip()
    area = area.strip()

    if keyword:
        queryset = queryset.filter(Q(title__icontains=keyword) | Q(description__icontains=keyword))
    if area:
        # Postcodes are matched from the start, so "LS6" finds "LS6 1AB" but not "WLS6".
        queryset = queryset.filter(postcode__istartswith=area)
    if category in Listing.Category.values:
        queryset = queryset.filter(category=category)
    if deadline_before:
        queryset = queryset.filter(collection_deadline__date__lte=deadline_before)
    return queryset
