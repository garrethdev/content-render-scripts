# Batch 2 formats (Trends, 2026-12-24)

Two Character 6 formats taken from the Trends page:

- **girl_to_girl** (`girl_to_girl_video`): one yellow question over a kitchen clip of her, placed below her face. After @rayleen.talks (815K views). Her own answer goes in `pinned_comment` and is posted as the first comment.
- **the_text** (`text_thread_video`): a dark mode text thread on black, messages appear one at a time, her side blue on the right. After @leftonread.daily (1M views).

Copy comes from the n8n workflow "TEST - Batch 2 Writer (Girl To Girl, The Text)" (YS9VpQZ84oI0UZ86).

```
SF_DIR=/path/to/sf-fonts python3 render_batch2.py pieces.json out/ [ids...]
```

SF Pro is not in this repo (licence). Without SF_DIR it falls back to Inter.
