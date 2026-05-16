import os
import sys
import shutil
import zipfile
from datetime import datetime
from html.parser import HTMLParser

# DETERMINISTIC DIRECTORY MAP
ENGINE_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(ENGINE_DIR)

SRC_DIR = os.path.normpath(os.path.join(BASE_DIR, "ruimanuelalmeidapinheiro.github.io"))
DIST_DIR = os.path.normpath(os.path.join(BASE_DIR, "test_compiled_site"))

class HTMLStructuralEvaluator(HTMLParser):
    def __init__(self):
        super().__init__()
        self.precompiled_js_detected = False
        self.has_transformer = False
        self.total_js_chars = 0
        self.in_script_block = False

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        if tag == 'script':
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

def create_source_backup():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_filename = f"Source_Backup_{timestamp}.zip"
    backup_path = os.path.join(BASE_DIR, backup_filename)
    print(f"[Backup] Compressing raw source sandbox into: {backup_filename}")
    
    with zipfile.ZipFile(backup_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(SRC_DIR):
            for file in files:
                file_abs = os.path.join(root, file)
                rel_path = os.path.relpath(file_abs, SRC_DIR)
                zipf.write(file_abs, os.path.join("ruimanuelalmeidapinheiro.github.io", rel_path))

def main():
    print("================================================================")
    print("             RUIGEMINICOMPILER ORCHESTRATION START             ")
    print("================================================================")

    if not os.path.exists(SRC_DIR):
        print(f"[ERROR] Source directory not found at: {SRC_DIR}")
        sys.exit(1)

    # 1. Archive Current Source State
    create_source_backup()

    # 2. Rebuild the Local Staging Environment Directory
    print(f"[Setup] Reinitializing target folder: {DIST_DIR}")
    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)
    os.makedirs(DIST_DIR)

    # 3. Import Transformation Sub-Pipelines
    try:
        from pipelines import convert_images, convert_css, convert_html_js
        print("[Setup] Sub-pipelines loaded successfully.")
    except ImportError as e:
        print(f"[ERROR] Pipeline script import failure: {e}")
        sys.exit(1)

    # 4. Migrate Sound Assets
    audio_file = "imagine.mp3"
    audio_path = os.path.join(SRC_DIR, audio_file)
    if os.path.exists(audio_path):
        print(f"[Assets] Copying baseline sound layer: {audio_file}")
        shutil.copy2(audio_path, os.path.join(DIST_DIR, audio_file))

    # 5. Core Compilation Pass
    compiled_count = 0
    for file_name in os.listdir(SRC_DIR):
        file_path = os.path.join(SRC_DIR, file_name)
        if os.path.isfile(file_path) and file_name.endswith(".html"):
            print(f"\n[Processing] File: {file_name}")
            
            with open(file_path, "r", encoding="utf-8") as f:
                html_content = f.read()

            evaluator = HTMLStructuralEvaluator()
            evaluator.feed(html_content)
            
            # Execute Transform Steps
            working_content = html_content
            working_content = convert_images.process(working_content, SRC_DIR)
            working_content = convert_css.process(working_content)
            
            if evaluator.precompiled_js_detected or evaluator.has_transformer:
                print(f" [JS Pipeline] Code footprint match found. Injections bypassed safely.")
            else:
                print(f" [JS Pipeline] Applying head execution layer...")
                working_content = convert_html_js.process(working_content)

            # Write Final File to test_compiled_site
            target_path = os.path.join(DIST_DIR, file_name)
            with open(target_path, "w", encoding="utf-8") as f:
                f.write(working_content)
            print(f" [Success] File committed to: test_compiled_site/{file_name}")
            compiled_count += 1

    print("\n================================================================")
    print(f"    EXECUTION PASSED COMPLETE: {compiled_count} PAGES BUILT TO DISK")
    print("================================================================")

if __name__ == "__main__":
    main()