from django import template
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
