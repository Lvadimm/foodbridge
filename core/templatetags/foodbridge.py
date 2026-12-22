from datetime import timedelta

from django import template
from django.utils import timezone
from django.utils.html import format_html

register = template.Library()

# Bootstrap colour for each listing status.
BADGE_COLOURS = {
    "available": "success",
    "reserved": "warning",
    "collected": "secondary",
    "expired": "danger",
}


@register.simple_tag
def status_badge(listing):
    colour = BADGE_COLOURS.get(listing.status, "light")
    return format_html(
        '<span class="badge text-bg-{}">{}</span>', colour, listing.get_status_display()
    )


# Bootstrap Icons name for each food category.
CATEGORY_ICONS = {
    "bakery": "bi-basket",
    "fruit_veg": "bi-apple",
    "dairy": "bi-cup-straw",
    "meat_fish": "bi-egg-fried",
    "prepared": "bi-fire",
    "packaged": "bi-box-seam",
}


@register.simple_tag
def category_icon(category):
    icon = CATEGORY_ICONS.get(category, "bi-bag")
    return format_html('<span class="cat-icon cat-{}"><i class="bi {}"></i></span>', category, icon)


@register.filter
def time_left(deadline):
    """Short countdown to a collection deadline, e.g. "3h left" or "2 days left"."""
    seconds = (deadline - timezone.now()).total_seconds()
    if seconds <= 0:
        return "Deadline passed"
    hours = int(seconds // 3600)
    if hours < 1:
        return f"{int(seconds // 60)} min left"
    if hours < 24:
        return f"{hours}h left"
    days = hours // 24
    return f"{days} day{'s' if days > 1 else ''} left"


@register.filter
def is_soon(deadline):
    """True when there's less than six hours to collect."""
    return deadline - timezone.now() < timedelta(hours=6)
