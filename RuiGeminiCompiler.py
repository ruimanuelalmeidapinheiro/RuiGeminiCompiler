import os
import sys
import shutil
from html.parser import HTMLParser

__SYSTEM_VERSION__ = "3.0.0"
__RELEASE_DATE__   = "2026/05/16"

# STRICT DIRECTORY CONFIGURATION
# Engine runs inside \RuiGeminiCompiler\, looks one level up for data sandboxes
ENGINE_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(ENGINE_DIR)

SRC_DIR = os.path.normpath(os.path.join(BASE_DIR, "ruimanuelalmeidapinheiro.github.io"))
DIST_DIR = os.path.normpath(os.path.join(BASE_DIR, "test_compiled_site"))

class HTMLStructuralEvaluator(HTMLParser):
    def __init__(self):
        super().__init__()
        self.detected_images = []
        self.precompiled_js_detected = False
        self.has_transformer = False
        self.total_js_chars = 0
        self.in_script_block = False

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        if tag == 'img':
            if 'src' in attr_dict:
                self.detected_images.append(attr_dict['src'])
            if 'srcset' in attr_dict:
                paths = [urls.strip().split(' ')[0] for urls in attr_dict['srcset'].split(',')]
                self.detected_images.extend(paths)
        elif tag == 'source' and 'srcset' in attr_dict:
            self.detected_images.append(attr_dict['srcset'])
        elif tag == 'meta':
            if attr_dict.get('property', '').startswith('og:image') and 'content' in attr_dict:
                self.detected_images.append(attr_dict['content'])
        elif tag == 'script':
            self.in_script_block = True
            src = attr_dict.get('src', '')
            if '.min.js' in src or '_compiled.js' in src or attr_dict.get('type') == 'module':
                self.precompiled_js_detected = True

    def handle_data(self, data):
        if self.in_script_block:
            self.total_js_chars += len(data)
            if "window.Transformer" in data or "Transformer = {" in data:
                self.has_transformer = True

    def handle_endtag(self, tag):
        if tag == 'script':
            self.in_script_block = False

def main():
    print("================================================================")
    print(f"         RUIGEMINICOMPILER v{__SYSTEM_VERSION__} · FIXED ARCHITECTURE           ")
    print("================================================================")
    
    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)
    os.makedirs(DIST_DIR)

    try:
        from pipelines import convert_images, convert_css, convert_html_js
    except ImportError as e:
        print(f"[!] System Failure: Module import sequence failed: {e}")
        sys.exit(1)

    audio_file = "imagine.mp3"
    audio_path = os.path.join(SRC_DIR, audio_file)
    if os.path.exists(audio_path):
        shutil.copy2(audio_path, os.path.join(DIST_DIR, audio_file))

    for file_name in os.listdir(SRC_DIR):
        file_path = os.path.join(SRC_DIR, file_name)
        if os.path.isfile(file_path) and file_name.endswith(".html"):
            print(f"[-->] Processing: {file_name}")
            
            with open(file_path, "r", encoding="utf-8") as f:
                raw_html_content = f.read()

            evaluator = HTMLStructuralEvaluator()
            evaluator.feed(raw_html_content)
            
            skip_js_pipeline = False
            if evaluator.precompiled_js_detected or evaluator.has_transformer or evaluator.total_js_chars > 50000:
                skip_js_pipeline = True

            working_content = raw_html_content
            working_content = convert_images.process(working_content, SRC_DIR)
            working_content = convert_css.process(working_content)
            
            if not skip_js_pipeline:
                working_content = convert_html_js.process(working_content)

            target_output_path = os.path.join(DIST_DIR, file_name)
            temp_output_path = target_output_path + ".tmp"
            
            with open(temp_output_path, "w", encoding="utf-8") as f:
                f.write(working_content)
                f.flush()
                os.fsync(f.fileno()) 

            if os.path.exists(target_output_path):
                os.remove(target_output_path)
            os.rename(temp_output_path, target_output_path)
            
            print(f"[✔] Committed: {file_name}")

if __name__ == "__main__":
    main()