#!/usr/bin/env python3
"""
Generate a social media content calendar.
Usage: python generate_calendar.py /path/to/vault --weeks 4
"""

import argparse
from datetime import datetime, timedelta
from pathlib import Path
import json


# Default content themes by day of week
DEFAULT_THEMES = {
    0: [  # Monday
        {'platform': 'linkedin', 'type': 'thought_leadership', 'topic': 'Industry insights'},
        {'platform': 'twitter', 'type': 'engagement', 'topic': 'Week kickoff'}
    ],
    1: [  # Tuesday
        {'platform': 'linkedin', 'type': 'educational', 'topic': 'How-to content'}
    ],
    2: [  # Wednesday
        {'platform': 'facebook', 'type': 'community', 'topic': 'Behind-the-scenes'},
        {'platform': 'instagram', 'type': 'visual', 'topic': 'Team/workspace'}
    ],
    3: [  # Thursday
        {'platform': 'linkedin', 'type': 'business_update', 'topic': 'Company news'},
        {'platform': 'twitter', 'type': 'thought_leadership', 'topic': 'Quick tips'}
    ],
    4: [  # Friday
        {'platform': 'instagram', 'type': 'engagement', 'topic': 'Weekend inspiration'},
        {'platform': 'twitter', 'type': 'curated', 'topic': 'Weekly roundup'}
    ]
}

# Optimal posting times by platform
OPTIMAL_TIMES = {
    'linkedin': '10:00',
    'twitter': '14:00',
    'facebook': '13:00',
    'instagram': '11:30'
}


def generate_calendar(vault_path: str, weeks: int = 4, start_date: datetime = None):
    """
    Generate a social media content calendar.

    Args:
        vault_path: Path to the Obsidian vault
        weeks: Number of weeks to plan
        start_date: Starting date (defaults to next Monday)
    """
    vault = Path(vault_path)

    # Start from next Monday if not specified
    if start_date is None:
        today = datetime.now()
        days_until_monday = (7 - today.weekday()) % 7
        if days_until_monday == 0:
            days_until_monday = 7
        start_date = today + timedelta(days=days_until_monday)
        start_date = start_date.replace(hour=0, minute=0, second=0, microsecond=0)

    calendar = []

    for week in range(weeks):
        week_start = start_date + timedelta(weeks=week)

        for day_offset in range(5):  # Monday to Friday
            current_date = week_start + timedelta(days=day_offset)
            day_of_week = current_date.weekday()

            if day_of_week in DEFAULT_THEMES:
                for item in DEFAULT_THEMES[day_of_week]:
                    post_time = OPTIMAL_TIMES.get(item['platform'], '12:00')
                    scheduled_dt = current_date.replace(
                        hour=int(post_time.split(':')[0]),
                        minute=int(post_time.split(':')[1])
                    )

                    calendar.append({
                        'date': current_date.strftime('%Y-%m-%d'),
                        'day': current_date.strftime('%A'),
                        'platform': item['platform'],
                        'content_type': item['type'],
                        'topic': item['topic'],
                        'scheduled_time': scheduled_dt.isoformat(),
                        'status': 'planned',
                        'week': week + 1
                    })

    # Generate markdown calendar
    md_content = generate_markdown(calendar, weeks)

    # Save calendar
    calendar_file = vault / 'Social_Media_Calendar.md'
    calendar_file.write_text(md_content)

    # Also save as JSON for programmatic access
    json_file = vault / 'Social_Media_Calendar.json'
    json_file.write_text(json.dumps(calendar, indent=2))

    print(f"✅ Generated calendar with {len(calendar)} posts")
    print(f"   Period: {start_date.strftime('%Y-%m-%d')} to {(start_date + timedelta(weeks=weeks)).strftime('%Y-%m-%d')}")
    print(f"   Saved to: {calendar_file}")

    return calendar


def generate_markdown(calendar: list, weeks: int) -> str:
    """Generate markdown content for the calendar."""

    content = f"""# Social Media Content Calendar

**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M')}
**Period**: {weeks} weeks
**Total Posts**: {len(calendar)}

---

## Summary

| Platform | Posts | Frequency |
|----------|-------|-----------|
| LinkedIn | {len([p for p in calendar if p['platform'] == 'linkedin'])} | {len([p for p in calendar if p['platform'] == 'linkedin']) // weeks}x/week |
| Twitter | {len([p for p in calendar if p['platform'] == 'twitter'])} | {len([p for p in calendar if p['platform'] == 'twitter']) // weeks}x/week |
| Facebook | {len([p for p in calendar if p['platform'] == 'facebook'])} | {len([p for p in calendar if p['platform'] == 'facebook']) // weeks}x/week |
| Instagram | {len([p for p in calendar if p['platform'] == 'instagram'])} | {len([p for p in calendar if p['platform'] == 'instagram']) // weeks}x/week |

---

"""

    # Group by week
    for week_num in range(1, weeks + 1):
        week_posts = [p for p in calendar if p['week'] == week_num]
        if not week_posts:
            continue

        week_start = datetime.strptime(week_posts[0]['date'], '%Y-%m-%d')
        week_end = week_start + timedelta(days=6)

        content += f"""## Week {week_num} ({week_start.strftime('%b %d')} - {week_end.strftime('%b %d')})

| Day | Platform | Type | Topic | Time | Status |
|-----|----------|------|-------|------|--------|
"""

        for post in week_posts:
            platform_emoji = {
                'linkedin': '💼',
                'twitter': '🐦',
                'facebook': '📘',
                'instagram': '📸'
            }.get(post['platform'], '📱')

            time_str = datetime.fromisoformat(post['scheduled_time']).strftime('%H:%M')

            content += f"| {post['day'][:3]} | {platform_emoji} {post['platform'].title()} | {post['content_type']} | {post['topic']} | {time_str} | ⬜ {post['status']} |\n"

        content += "\n"

    content += """---

## Status Legend

- ⬜ Planned - Not yet created
- 📝 Draft - Content written, needs review
- ✅ Approved - Ready to post
- 📤 Posted - Published
- ❌ Cancelled - Not posting

## Next Steps

1. Create content for upcoming posts
2. Get approval for drafted content
3. Schedule approved posts
4. Track engagement after posting

"""

    return content


def create_post_template(post: dict, vault_path: str):
    """Create a draft post file from calendar entry."""
    vault = Path(vault_path)
    drafts_dir = vault / 'Social_Drafts'
    drafts_dir.mkdir(exist_ok=True)

    filename = f"{post['date']}_{post['platform']}.md"
    filepath = drafts_dir / filename

    content = f"""---
type: social_post
platform: {post['platform']}
status: draft
scheduled_time: {post['scheduled_time']}
content_type: {post['content_type']}
---

# {post['topic']}

[Write your post content here]

---

## Checklist

- [ ] Content written
- [ ] Grammar checked
- [ ] Hashtags added
- [ ] Image/media attached (if needed)
- [ ] Submitted for approval

## Notes

Topic suggestion: {post['topic']}
Content type: {post['content_type']}
"""

    filepath.write_text(content)
    return filepath


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate social media calendar')
    parser.add_argument('vault_path', help='Path to the Obsidian vault')
    parser.add_argument('--weeks', type=int, default=4,
                        help='Number of weeks to plan (default: 4)')
    parser.add_argument('--create-drafts', action='store_true',
                        help='Also create draft files for each post')

    args = parser.parse_args()

    calendar = generate_calendar(args.vault_path, args.weeks)

    if args.create_drafts:
        print("\nCreating draft files...")
        for post in calendar:
            filepath = create_post_template(post, args.vault_path)
            print(f"  Created: {filepath.name}")
