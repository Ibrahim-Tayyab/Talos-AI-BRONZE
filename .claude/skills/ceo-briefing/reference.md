# CEO Briefing Reference

## Data Collection Points

### Financial Data
- `/Accounting/Current_Month.md` - Transaction log
- `/Accounting/Budget_Status.md` - Budget vs actual
- `/Accounting/Subscriptions.md` - Recurring costs
- Revenue tracking from invoices

### Task Data
- `/Tasks/Done/` - Completed tasks
- `/Tasks/` - Active tasks
- `/Plans/` - In-progress plans
- `/Needs_Action/` - Pending items

### Communication Data
- Email volume and response times
- WhatsApp engagement
- Social media metrics

### Goals Data
- `Business_Goals.md` - Targets and KPIs
- Project milestones
- Quarterly objectives

## Briefing Schema

```yaml
---
type: ceo_briefing
period_start: YYYY-MM-DD
period_end: YYYY-MM-DD
generated: datetime
briefing_type: weekly|monthly|quarterly
---
```

## Section Specifications

### Executive Summary
- Maximum 100 words
- Highlight key wins and concerns
- Set tone for briefing
- Action-oriented language

### Financial Section
```markdown
## Financial Health

### Revenue
| Metric | Value | vs Target | Trend |
|--------|-------|-----------|-------|
| This Week | $X,XXX | XX% | ↑↓→ |
| MTD | $X,XXX | XX% | ↑↓→ |
| YTD | $X,XXX | XX% | ↑↓→ |

### Expenses
| Category | Budget | Spent | % Used |
|----------|--------|-------|--------|

### Cash Flow
- Net this period: $X,XXX
- Projected runway: X months
```

### Task Section
```markdown
## Operations

### Completed This Period
- [x] Task 1 - [Impact]
- [x] Task 2 - [Impact]

### In Progress
| Task | Progress | Due | Owner |
|------|----------|-----|-------|

### Blocked
| Task | Blocker | Days Stuck | Action |
|------|---------|------------|--------|
```

### Bottleneck Analysis
```markdown
## Bottlenecks & Risks

| Issue | Category | Impact | Likelihood | Mitigation |
|-------|----------|--------|------------|------------|

### Root Cause Analysis
[For major bottlenecks, brief analysis]

### Recommended Actions
1. [Action 1]
2. [Action 2]
```

### Proactive Suggestions
```markdown
## Proactive Suggestions

### Cost Optimization
- **[Item]**: [Current cost] → Suggested action
  - Potential savings: $X/month
  - Recommendation: [Action]

### Growth Opportunities
- **[Opportunity]**: [Description]
  - Potential impact: [Impact]
  - Next step: [Action]

### Upcoming Deadlines
| Date | Item | Impact if Missed |
|------|------|------------------|
```

### Metrics Dashboard
```markdown
## Key Metrics

| Metric | Target | Actual | Status | Trend |
|--------|--------|--------|--------|-------|
| Revenue | $X | $X | 🟢🟡🔴 | ↑↓→ |
| Expenses | <$X | $X | 🟢🟡🔴 | ↑↓→ |
| Tasks Done | X | X | 🟢🟡🔴 | ↑↓→ |
| Response Time | <Xh | Xh | 🟢🟡🔴 | ↑↓→ |
```

## Status Indicators

| Indicator | Meaning |
|-----------|---------|
| 🟢 | On track / Good |
| 🟡 | Warning / Attention needed |
| 🔴 | Critical / Behind |
| ↑ | Improving trend |
| ↓ | Declining trend |
| → | Stable trend |

## Scheduling

### Weekly Briefing
- Data collection: Sunday 6 PM
- Generation: Sunday 10 PM
- Delivery: Monday 8 AM
- Review cycle: Before weekly planning

### Monthly Briefing
- Data collection: Last day, 6 PM
- Generation: Last day, 10 PM
- Delivery: 1st of month, 8 AM
- Review cycle: Monthly strategy session

### Quarterly Briefing
- Data collection: Last week of quarter
- Generation: Last day of quarter
- Delivery: First week of new quarter
- Review cycle: Quarterly planning session

## Quality Checklist

- [ ] All data sources accessed and current
- [ ] Calculations verified
- [ ] Trends accurately represented
- [ ] Actionable recommendations included
- [ ] No sensitive data exposed
- [ ] Formatting consistent
- [ ] Executive summary reflects content
