from datetime import timedelta
from functools import lru_cache

from django import template
from django.contrib.staticfiles import finders
from django.utils import timezone
from django.utils.html import format_html
from django.utils.safestring import mark_safe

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


@lru_cache
def _svg(name):
    path = finders.find(f"vendor/heroicons/{name}.svg")
    if path is None:
        raise ValueError(f"No icon called {name!r}")
    with open(path) as f:
        return f.read().strip()


@register.simple_tag
def icon(name):
    """Inline a Heroicons SVG so it takes the text colour and size."""
    return mark_safe(_svg(name).replace("<svg ", '<svg class="icon" ', 1))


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
