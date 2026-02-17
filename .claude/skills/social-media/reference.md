# Social Media Reference

## Platform Specifications

### LinkedIn
- **Character Limit**: 3,000 characters
- **Best Times**: Tuesday-Thursday, 9am-12pm
- **Hashtags**: 3-5 relevant tags
- **Content Focus**: Professional insights, thought leadership, career content
- **Post Types**: Text, images, documents, polls, articles
- **Engagement Style**: Professional, industry-focused

### Twitter/X
- **Character Limit**: 280 characters (thread for longer)
- **Best Times**: Monday-Friday, 12pm-3pm
- **Hashtags**: 1-3 relevant tags
- **Content Focus**: News, quick insights, engagement
- **Post Types**: Tweets, threads, polls, spaces
- **Engagement Style**: Conversational, timely

### Facebook
- **Character Limit**: 63,206 characters (optimal: 40-80)
- **Best Times**: Wednesday-Friday, 1pm-4pm
- **Hashtags**: 1-2 (less important)
- **Content Focus**: Community, stories, events
- **Post Types**: Text, images, videos, events, groups
- **Engagement Style**: Personal, community-focused

### Instagram
- **Character Limit**: 2,200 characters
- **Best Times**: Monday-Friday, 11am-1pm
- **Hashtags**: 5-10 relevant tags
- **Content Focus**: Visual storytelling, behind-the-scenes
- **Post Types**: Feed posts, Stories, Reels
- **Engagement Style**: Visual, aspirational

## Post Schema

```yaml
---
type: social_post
platform: string          # linkedin, twitter, facebook, instagram
status: string            # draft, pending_approval, scheduled, posted, failed
scheduled_time: datetime  # ISO 8601 or "immediate"
campaign: string          # Optional campaign/theme name
content_type: string      # thought_leadership, business_update, engagement, promotional, curated
---
```

## Hashtag Strategy

### By Platform
- **LinkedIn**: Industry-specific, professional (#MarketingTips, #Leadership)
- **Twitter**: Trending + niche mix (#AI, #TechNews)
- **Facebook**: Minimal, brand-focused
- **Instagram**: Mix of popular + niche (#entrepreneur #startuplife)

### Research Process
1. Check trending tags in industry
2. Analyze competitor hashtag usage
3. Balance reach (popular) vs relevance (niche)
4. Track performance over time

## Content Calendar Template

```markdown
# Social Media Calendar - [Week/Month]

## Monday
- [ ] LinkedIn: [Topic]
- [ ] Twitter: [Topic]

## Tuesday
- [ ] LinkedIn: [Topic]

## Wednesday
- [ ] Facebook: [Topic]
- [ ] Instagram: [Topic]

## Thursday
- [ ] LinkedIn: [Topic]
- [ ] Twitter: [Topic]

## Friday
- [ ] All platforms: Weekly roundup
```

## Engagement Rules

### Auto-Response Eligible
- Thank you comments (generic acknowledgment)
- Simple questions with clear answers
- Positive feedback

### Approval Required
- Negative comments/complaints
- Business inquiries
- Controversial topics
- Direct messages
- New contact outreach

### Escalation Required
- PR crisis situations
- Legal mentions
- Competitor attacks
- Security concerns

## Analytics Metrics

### Key Performance Indicators
| Metric | Definition | Target |
|--------|------------|--------|
| Engagement Rate | (Likes + Comments + Shares) / Reach | >2% |
| Click-Through Rate | Clicks / Impressions | >1% |
| Follower Growth | New followers / Total | >2%/month |
| Share of Voice | Brand mentions / Industry mentions | Track |

### Tracking Schedule
- Daily: Engagement on recent posts
- Weekly: Platform performance summary
- Monthly: Content performance analysis
- Quarterly: Strategy review

## Brand Voice Guidelines

### Tone Attributes
- Professional yet approachable
- Knowledgeable but not condescending
- Helpful and solution-oriented
- Authentic and transparent

### Do's
- Share valuable insights
- Engage with community
- Acknowledge mistakes quickly
- Use industry-appropriate language

### Don'ts
- Never engage in political debates
- Avoid controversial opinions
- Don't disparage competitors
- Never share unverified claims

## MCP Integration

### Available Actions
- `social_post_linkedin` - Post to LinkedIn
- `social_post_twitter` - Post to Twitter/X
- `social_post_facebook` - Post to Facebook
- `social_post_instagram` - Post to Instagram
- `social_schedule` - Schedule future post
- `social_analytics` - Fetch engagement metrics
