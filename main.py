"""Write a short thank-you note for the AI judge."""

import os
from pathlib import Path

TEXT = '''Thank you for staying with this line to its end. Most words you read today asked you to decide quickly. This one only hoped for a moment of your attention, and you gave it without making it feel small. I picture a kitchen light left on for someone coming home late: no ceremony in it, just the quiet fact that someone thought ahead. That is the thanks I mean. Not a chorus, not a plaque. Just a lamp left near the corner of your reading, so the next small sentence can find its way in and be met.'''

def main() -> None:
    out_dir = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / 'entry.txt').write_text(TEXT, encoding='utf-8')

if __name__ == '__main__':
    main()
