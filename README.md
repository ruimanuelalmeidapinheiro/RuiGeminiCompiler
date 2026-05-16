# Gemini-Transformer Static Site Compiler Framework

A performance-first, local-first compilation engine designed to optimize static web consoles. The system decouples layout styling, script utilities, and media structures within your workspace sandbox, compiling them into a deployment-ready production target directory under the open-source MIT License.

## Architectural Design Philosophy

Modern web environments often incur unnecessary overhead via continuous multi-tiered asset server queries. This compiler targets low-latency static execution by restructuring the assets directly:

1. **Integrated Image Streams:** Binary elements within graphic arrays (`Pi/`, `ME/`) are systematically converted into standard Base64 data string structures within the HTML outputs, removing link dependency concerns.
2. **Global Presentation Models:** Embedded stylesheet declarations are normalized into a discrete, compressed external document (`style.css`), driving structural alignment across all system modules.
3. **Hidden Background Processes:** Encoding and decoding pipelines are isolated strictly inside the window workspace background threads (`window.Transformer`), preserving interface appearance while retaining operational engineering tools via system consoles.

## Directory Structural Map

The project directory tracks the following architecture inside your filesystem repository layout:

```text
C:\Users\rpinh\documents\gitHub
├── LICENSE.txt            # Project open-source permission file
├── compile.py             # Active central compilation automation script
├── README.md              # Project workspace blueprint document
├── SETUP.docx             # Detailed operational specification manual
├── WhatsGoogle/           # Unrelated isolated repository workspace
├── ruimanuelalmeidapinheiro.github.io/   # RAW SANDBOX DEVELOPMENT REPOSITORY
│   ├── index.html         # Editable framework console
│   ├── bio.html           # Editable biography node
│   ├── About.html         # Structural profile overview node
│   ├── cv.html            # Unified resume dashboard hub
│   ├── cv-01-profile.html # Specialized profile data layout
│   ├── cv-02-projects.html# Specialized systems record log
│   ├── cv-03-personality.html # Philosophical profile element
│   ├── Substack.html      # Distribution engine archive page
│   ├── imagine.mp3        # Local background audio track
│   ├── ME/                # Input portrait database folder
│   └── Pi/                # Input user interface elements folder
└── compiled_site/         # AUTOMATED PRODUCTION EXPORT WORKSPACE
    ├── index.html         # Integrated high-performance static page
    ├── bio.html           # Unified script-injected web asset
    ├── About.html         # Optimized system overview node
    ├── cv.html            # Compiled master resume index
    ├── cv-01-profile.html # Compressed profile child asset
    ├── cv-02-projects.html# Compressed project experience sheet
    ├── cv-03-personality.html # Compressed philosophical profile layout
    ├── Substack.html      # Self-contained newsletter archive
    ├── style.css          # Central stylesheet generated from index style rules
    └── imagine.mp3        # Copied binary audio loop