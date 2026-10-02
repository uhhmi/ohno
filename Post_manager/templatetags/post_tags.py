from django import template

register = template.Library()


@register.filter
def post_id(obj):
    return f"{obj.poster_id}{obj.id}"