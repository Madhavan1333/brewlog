import re
import sqlalchemy as sa
from app import db
from app.models import Tag

TAG_PATTERN = re.compile(r'#(\S+)')


def extract_tags(text):
    """Return the hashtags in a post, without the # and without repeats."""
    return sorted(set(TAG_PATTERN.findall(text)))


def get_or_create_tags(names):
    """Look up each tag by name, creating the ones that don't exist yet."""
    tags = []
    for name in names:
        tag = db.session.scalar(sa.select(Tag).where(Tag.name == name))
        if tag is None:
            tag = Tag(name=name)
            db.session.add(tag)
        tags.append(tag)
    return tags
