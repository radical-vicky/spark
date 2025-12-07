from django import template

register = template.Library()

@register.filter
def intcomma(value):
    """Format number with commas."""
    try:
        value = float(value)
        if value.is_integer():
            value = int(value)
        return f"{value:,}"
    except (ValueError, TypeError, AttributeError):
        return value

@register.filter
def filter_status(bookings, status):
    """Filter bookings by status."""
    if not bookings:
        return []
    return [b for b in bookings if b.status == status]