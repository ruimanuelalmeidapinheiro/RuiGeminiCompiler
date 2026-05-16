import re

def process(html_content):
    if "window.Transformer" in html_content or "Transformer = {" in html_content:
        return html_content

    background_script = """
<script>
(function() {
    if (typeof window.Transformer === 'undefined') {
        var engine = {
            encode: function(str) {
                if (!str) return '';
                try {
                    return btoa(String.fromCodePoint(...new TextEncoder().encode(str)));
                } catch (err) {
                    return '';
                }
            },
            decode: function(b64) {
                if (!b64) return '';
                try {
                    return new TextDecoder().decode(Uint8Array.from(atob(b64), m => m.codePointAt(0)));
                } catch (err) {
                    return '';
                }
            }
        };
        Object.defineProperty(window, 'Transformer', {
            value: Object.freeze(engine),
            writable: false,
            configurable: false
        });
    }
})();
</script>
"""

    head_pattern = r'(<head[^>]*>)'
    modified_content, count = re.subn(head_pattern, lambda m: m.group(0) + background_script, html_content, count=1, flags=re.IGNORECASE)
    
    if count == 0:
        closing_pattern = r'(</body>|$)'
        modified_content, _ = re.subn(closing_pattern, lambda m: background_script + m.group(0), html_content, count=1, flags=re.IGNORECASE)

    return modified_content