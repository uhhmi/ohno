import re

from django import template
from django.utils.html import escape
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter
def comment_references(content):
    pattern = r"&gt;&gt;([A-Z0-9]{10})"

    content = escape(content)

    return mark_safe(
        re.sub(
            pattern,
            r'<a href="#\1" class="comment--reference">&gt;&gt;\1</a>',
            content,
        )
    )