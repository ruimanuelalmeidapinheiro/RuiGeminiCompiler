import re

def process(html_content):
    print("  [CSS Pipeline] Verifying localized style layouts...")
    # Clears comment noise inside style elements to optimize footprint
    html_content = re.sub(r'/\*.*?\*/', '', html_content, flags=re.DOTALL)
    return html_content