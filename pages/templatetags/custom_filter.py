from decimal import Decimal, InvalidOperation

from django import template

register = template.Library()


@register.filter
def add_meyous(value, arg):
    if value is None or arg is None:
        return value
    try:
        return Decimal(str(value)) * Decimal(str(arg))
    except (InvalidOperation, ValueError, TypeError):
        return value
