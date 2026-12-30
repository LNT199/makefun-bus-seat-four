from pathlib import Path

excuse = "Marcus, I saw you waving in my wing mirror, but your mother in seat four told my driver 'keep driving, he's grounded' — and after nine years of her Christmas biscuits, I know whose side I'm on."
print(excuse)

try:
    Path("/output/entry.txt").write_text(excuse, encoding="utf-8")
except OSError:
    pass
