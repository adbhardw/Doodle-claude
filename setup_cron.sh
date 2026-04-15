#!/usr/bin/env bash
# ─────────────────────────────────────────────────────────────
# setup_cron.sh  –  Install an 8 AM daily cron job for the
#                   news scheduler (Linux / macOS)
# Usage:
#   chmod +x setup_cron.sh
#   ./setup_cron.sh
# ─────────────────────────────────────────────────────────────

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON="$(command -v python3)"
SCHEDULER="$SCRIPT_DIR/news_scheduler.py"
LOG="$SCRIPT_DIR/news_briefing.log"

# Pass your NewsAPI key here, or export it in your shell profile
NEWS_API_KEY="${NEWS_API_KEY:-}"

if [ -z "$PYTHON" ]; then
  echo "ERROR: python3 not found. Please install Python 3."
  exit 1
fi

CRON_LINE="0 8 * * * NEWS_API_KEY=$NEWS_API_KEY $PYTHON $SCHEDULER --now >> $LOG 2>&1"

# Add to crontab only if not already present
(crontab -l 2>/dev/null | grep -v "news_scheduler.py"; echo "$CRON_LINE") | crontab -

echo "Cron job installed:"
echo "  $CRON_LINE"
echo ""
echo "Logs will be written to: $LOG"
echo ""
echo "To verify:  crontab -l | grep news_scheduler"
echo "To remove:  crontab -l | grep -v news_scheduler | crontab -"
