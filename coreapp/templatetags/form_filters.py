# coreapp/templatetags/form_filters.py
from django import template

register = template.Library()

@register.filter
def is_image_field(field):
    return field.field.widget.__class__.__name__ in ['ClearableFileInput', 'FileInput']