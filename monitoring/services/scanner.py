from monitoring.models import Keyword, ContentItem, Flag
from django.utils.dateparse import parse_datetime
from .matcher import calculate_score


def should_create_flag(existing_flag, content_item):
    # If no flag exists → create one
    if not existing_flag:
        return True

    # If not marked irrelevant → allow
    if existing_flag.status != 'irrelevant':
        return True

    # If never reviewed → allow
    if not existing_flag.last_reviewed_at:
        return True

    # Only allow if content updated
    return content_item.last_updated > existing_flag.last_reviewed_at


def run_scan(content_list):
    keywords = Keyword.objects.all()

    for content_data in content_list:
        # 🔥 FIX: convert string → datetime
        last_updated_dt = parse_datetime(content_data['last_updated'])

        content_item, _ = ContentItem.objects.update_or_create(
            title=content_data['title'],
            defaults={
                'body': content_data['body'],
                'source': content_data['source'],
                'last_updated': last_updated_dt
            }
        )

        for keyword in keywords:
            score = calculate_score(keyword.name, content_item)

            if score == 0:
                continue

            existing_flag = Flag.objects.filter(
                keyword=keyword,
                content_item=content_item
            ).first()

            # 🔥 FIX: safe suppression check
            if not should_create_flag(existing_flag, content_item):
                continue

            Flag.objects.update_or_create(
                keyword=keyword,
                content_item=content_item,
                defaults={
                    'score': score,
                    'status': 'pending'
                }
            )