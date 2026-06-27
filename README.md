# 🏗️ AI Structural & Architectural Drawing Reviewer

An AI-powered automated technical auditing tool designed for Senior Structural Engineers, Structural Design Reviewers, and Construction Technical Auditors. This system leverages Google's Gemini Multimodal AI (`gemini-2.5-pro`) to analyze structural and architectural construction drawings, identify critical coordination conflicts, verify completeness, and generate comprehensive technical review reports in Arabic (اللغة العربية).

---

## 📂 Overview & Workflow

The project operates on a clean and organized **Input $\rightarrow$ Processing $\rightarrow$ Output** pipeline:

```mermaid
flowchart LR
    A[📁 Input Folder\nDrawings & PDFs] --> B[⚙️ AI Review Engine\nmain.py / Gemini 2.5 Pro]
    B --> C[📊 Output Folder\nMD, HTML & PDF Reports]
```

1. **Input Stage**: Place your architectural and structural drawing sets (PDFs or images) into the [input](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/input) directory.
2. **Analysis Stage**: Run the automated execution script [run.sh](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/run.sh) or execute [main.py](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/main.py). The system uploads the drawings and evaluates them against comprehensive auditing prompts defined in [structural_review.md](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/prompts/structural_review.md).
3. **Output Stage**: Detailed multi-format engineering review reports are translated into Arabic and saved directly to the [output](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/output) directory.

---

## 📥 Input Directory ([input](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/input))

The [input](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/input) directory serves as the staging area for all project construction documents prior to running the AI review.

### Supported File Formats:
- **PDF Documents** (`.pdf`) – e.g., complete structural drawing sets such as [Farmhouse_Drawing_Set_V-001.pdf](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/input/Farmhouse_Drawing_Set_V-001.pdf).
- **Image Sheets** (`.png`, `.jpg`, `.jpeg`, `.webp`) – e.g., individual plan clippings or structural sections.

### Recommended Documents to Upload:
- **Structural Drawings**: Foundation plans, column and beam layouts, slab reinforcement details, and structural schedules.
- **Architectural Drawings**: Floor plans, sections, and elevations (crucial for cross-disciplinary clash detection).
- **Soil / Geotechnical Reports**: For verifying foundation criteria and allowable bearing capacities.

> [!IMPORTANT]
> The automation script checks the [input](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/input) directory before executing. If no drawing files are detected (excluding [README.md](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/input/README.md)), the script will prompt you to add documents and exit safely.

---

## 📤 Output Directory ([output](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/output))

Once the AI analysis is completed, all generated findings, tables, and executive summaries are formatted into professional engineering Arabic and stored in the [output](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/output) directory.

### Generated Report Formats:
1. **Markdown Report** ([review_report.md](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/output/review_report.md)):
   The raw structured markdown document containing issue classification tables (**Critical / حرج**, **Medium / متوسط**, **Minor / بسيط**), element observations, and recommended actions.
2. **HTML Web Report** ([review_report.html](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/output/review_report.html)):
   A beautifully styled, standalone HTML page featuring Right-to-Left (RTL) layout, typography optimized for Arabic (`Cairo` font), responsive data tables, and clean print-ready CSS styling.
3. **PDF Document** ([review_report.pdf](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/output/review_report.pdf)):
   A compiled PDF document generated automatically (via WeasyPrint) for seamless sharing with project contractors, architects, and supervising consultants.

---

## 🚀 Getting Started

### Prerequisites
- macOS, Linux, or Windows with Python 3.10+
- A Google Gemini API Key

### 1. Configure API Key
Ensure your Gemini API key is configured inside the [.env](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/.env) file at the root of the workspace:
```bash
echo "GEMINI_API_KEY=your_actual_api_key_here" > .env
```

### 2. Stage Your Input Drawings
Copy your structural and architectural project files into the [input](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/input) folder:
```bash
cp /path/to/project_drawings.pdf ./input/
```

### 3. Execute the Review
Run the automated runner script [run.sh](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/run.sh). It will automatically initialize the Python virtual environment ([.venv](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/.venv)), install necessary packages (`google-genai`, `python-dotenv`, `markdown`, `weasyprint`), and execute [main.py](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/main.py):
```bash
./run.sh
```

Alternatively, run manually via Python:
```bash
source .venv/bin/activate
python main.py
```

### 4. Review Output Reports
Open the generated HTML report directly in your web browser or view the PDF:
```bash
open output/review_report.html
```

---

## 🔍 Technical Review Scope

Guided by the auditing rules in [structural_review.md](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/prompts/structural_review.md) and [main.md](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/main.md), the system performs deep verification across:
- **Completeness Review**: Checking for general notes, foundation plans, footing schedules, column/beam layouts, and reinforcement details.
- **Grid & Alignment Coordination**: Ensuring consistency between structural grids and architectural dimensions.
- **Structural Elements Audit**: Evaluating foundations, columns, beams, slabs, stairs, and retaining/shear walls for continuity, overlaps, and clashes.
- **Architectural Cross-Check**: Identifying visible conflicts between structural elements and architectural openings, doors, windows, shafts, or room layouts.
- **Responsibility Assignment**: Directing corrective actions to the appropriate party (*Structural Designer*, *Architect*, *Contractor*, or *Supervising Consultant*).

---

## ⚠️ Liability Disclaimer
This review is a preliminary technical audit based solely on the drawings and information provided in the [input](file:///Users/wardsmac/Desktop/Ai-prompts/architectural-analyzing/input) directory. It does not constitute structural approval, design verification, or professional engineering certification. Final responsibility remains with the licensed structural engineer of record and the relevant approving authorities.
