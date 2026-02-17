# Watcher Management Reference

## Watcher Architecture

```
┌─────────────────────────────────────────────┐
│           EXTERNAL SOURCES                   │
├─────────────┬─────────────┬─────────────────┤
│   Gmail     │  WhatsApp   │   Bank APIs     │
└──────┬──────┴──────┬──────┴────────┬────────┘
       │             │               │
       ▼             ▼               ▼
┌─────────────────────────────────────────────┐
│            WATCHER PROCESSES                 │
│  ┌─────────┐ ┌─────────┐ ┌─────────────┐   │
│  │ Gmail   │ │WhatsApp │ │  Finance    │   │
│  │ Watcher │ │ Watcher │ │  Watcher    │   │
│  └────┬────┘ └────┬────┘ └──────┬──────┘   │
└───────┼───────────┼─────────────┼───────────┘
        │           │             │
        ▼           ▼             ▼
┌─────────────────────────────────────────────┐
│           /Needs_Action/ FOLDER              │
│  EMAIL_*.md  WHATSAPP_*.md  FINANCE_*.md    │
└─────────────────────────────────────────────┘
```

## Watcher Specifications

### Gmail Watcher
```yaml
name: gmail_watcher
source: Gmail API
check_interval: 120 seconds
output_prefix: EMAIL_
required_env:
  - GMAIL_CREDENTIALS
  - GMAIL_TOKEN
triggers:
  - is:unread
  - is:important
```

### WhatsApp Watcher
```yaml
name: whatsapp_watcher
source: WhatsApp Web (Playwright)
check_interval: 30 seconds
output_prefix: WHATSAPP_
required_env:
  - WHATSAPP_SESSION_PATH
keywords:
  - urgent
  - asap
  - invoice
  - payment
  - help
```

### Filesystem Watcher
```yaml
name: filesystem_watcher
source: Local folder (watchdog)
check_interval: realtime
output_prefix: FILE_
watch_path: /drop_folder/
file_types:
  - .pdf
  - .csv
  - .xlsx
  - .doc
```

### Finance Watcher
```yaml
name: finance_watcher
source: Bank API or CSV import
check_interval: 3600 seconds
output_prefix: FINANCE_
required_env:
  - BANK_API_TOKEN
```

## Process Management

### PM2 Configuration

```javascript
// ecosystem.config.js
module.exports = {
  apps: [
    {
      name: 'gmail-watcher',
      script: 'gmail_watcher.py',
      interpreter: 'python3',
      watch: false,
      autorestart: true,
      max_restarts: 10,
      env: {
        VAULT_PATH: '/path/to/vault'
      }
    },
    {
      name: 'whatsapp-watcher',
      script: 'whatsapp_watcher.py',
      interpreter: 'python3',
      watch: false,
      autorestart: true,
      max_restarts: 10
    },
    {
      name: 'file-watcher',
      script: 'filesystem_watcher.py',
      interpreter: 'python3',
      watch: false,
      autorestart: true
    }
  ]
};
```

### PM2 Commands
```bash
# Start all watchers
pm2 start ecosystem.config.js

# Check status
pm2 status

# View logs
pm2 logs gmail-watcher

# Restart a watcher
pm2 restart gmail-watcher

# Stop all
pm2 stop all

# Save for auto-start
pm2 save
pm2 startup
```

### Supervisord Configuration

```ini
; /etc/supervisor/conf.d/watchers.conf

[program:gmail_watcher]
command=python3 /path/to/gmail_watcher.py
directory=/path/to/project
user=username
autostart=true
autorestart=true
stderr_logfile=/var/log/gmail_watcher.err.log
stdout_logfile=/var/log/gmail_watcher.out.log

[program:whatsapp_watcher]
command=python3 /path/to/whatsapp_watcher.py
directory=/path/to/project
user=username
autostart=true
autorestart=true
stderr_logfile=/var/log/whatsapp_watcher.err.log
stdout_logfile=/var/log/whatsapp_watcher.out.log
```

## Error Handling

### Retry Logic
```python
def with_retry(max_attempts=3, base_delay=1, max_delay=60):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except TransientError as e:
                    if attempt == max_attempts - 1:
                        raise
                    delay = min(base_delay * (2 ** attempt), max_delay)
                    time.sleep(delay)
        return wrapper
    return decorator
```

### Error Categories
| Error Type | Examples | Recovery |
|------------|----------|----------|
| Transient | Network timeout, rate limit | Exponential backoff |
| Auth | Token expired | Re-authenticate, alert human |
| Logic | Parse error | Log and skip item |
| System | Disk full | Alert and pause |

## Monitoring

### Health Check File
Each watcher writes a heartbeat:
```
/Logs/watcher_health.json
{
  "gmail_watcher": {
    "last_check": "2026-01-07T10:30:00Z",
    "status": "healthy",
    "items_processed": 42
  },
  "whatsapp_watcher": {
    "last_check": "2026-01-07T10:30:15Z",
    "status": "healthy",
    "items_processed": 15
  }
}
```

### Dashboard Integration
```markdown
## Watcher Status

| Watcher | Status | Last Check | Items Today |
|---------|--------|------------|-------------|
| Gmail | 🟢 Running | 2 min ago | 12 |
| WhatsApp | 🟢 Running | 30 sec ago | 5 |
| Filesystem | 🟢 Running | Realtime | 3 |
| Finance | 🟡 Scheduled | 45 min ago | 0 |
```

## Security

### Credential Storage
- Use environment variables
- Never commit credentials
- Rotate tokens regularly

### Rate Limiting
- Respect API limits
- Implement backoff
- Queue excess requests

### Audit Logging
Log all watcher activity:
```json
{
  "timestamp": "2026-01-07T10:30:00Z",
  "watcher": "gmail",
  "action": "check",
  "items_found": 3,
  "items_processed": 3,
  "errors": []
}
```
