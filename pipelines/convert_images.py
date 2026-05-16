import os
import re
import base64
import mimetypes

def encode_file_to_base64(file_path):
    try:
        mime_type, _ = mimetypes.guess_type(file_path)
        if not mime_type and file_path.endswith('.gif'):
            mime_type = "image/gif"
        elif not mime_type:
            mime_type = "image/jpeg"
            
        with open(file_path, "rb") as f:
            return f"data:{mime_type};base64,{base64.b64encode(f.read()).decode('utf-8')}"
    except Exception as e:
        print(f"  [!] Image entry reading exception {file_path}: {e}")
        return None

def process(html_content, src_dir):
    # Precise Pattern 1: Target ONLY text strings bound inside explicit HTML img src attributes
    html_src_pattern = r'src=["\']((?:Pi|ME)/[^\s"\'<>]+?\.(?:jpg|jpeg|png|gif))["\']'
    html_matches = set(re.findall(html_src_pattern, html_content, re.IGNORECASE))
    
    # Precise Pattern 2: Target ONLY text strings bound inside explicit CSS URL wrappers
    css_url_pattern = r'url\(["\']?((?:Pi|ME)/[^\s"\'\)]+?\.(?:jpg|jpeg|png|gif))["\']?\)'
    css_matches = set(re.findall(css_url_pattern, html_content, re.IGNORECASE))
    
    # Combine the safe, verified visual asset paths
    all_valid_assets = html_matches.union(css_matches)
    
    for relative_path in all_valid_assets:
        normalized_path = relative_path.replace('/', os.sep).replace('\\', os.sep)
        actual_path = os.path.join(src_dir, normalized_path)
        
        if os.path.exists(actual_path):
            print(f"  [Image Pipeline] Safely Encoding Asset: {relative_path}")
            base64_uri = encode_file_to_base64(actual_path)
            if base64_uri:
                # Replace the path strictly where it belongs in src or url references
                html_content = html_content.replace(f'src="{relative_path}"', f'src="{base64_uri}"')
                html_content = html_content.replace(f"src='{relative_path}'", f"src='{base64_uri}'")
                html_content = html_content.replace(f"url('{relative_path}')", f"url('{base64_uri}')")
                html_content = html_content.replace(f'url("{relative_path}")', f'url("{base64_uri}")')
                html_content = html_content.replace(f"url({relative_path})", f"url('{base64_uri}')")
        else:
            print(f"  [Image Pipeline] Verified asset path missing from drive: {relative_path}")
            
    return html_content