# AI Video Synthesis System (Topic → Script → Blueprint → Manim Video)

This project is an **AI-powered video generation system** that converts a textual topic into a fully animated explainer video using Manim and LLM-generated content. It currently produces **silent** videos (no voiceover or background audio).

---

## ✨ Overview

The system runs as a command-line pipeline and takes a topic like:

- `How Perceptron Model`
- `How Neural Networks Work`
- `How Rockets Work`

Then it automatically generates:

1. A multi-scene **script** (Stage 1).
2. An **animation blueprint** (Stage 2).
3. A **rendered MP4 video** with topic-aware animations (Stage 3).

All of this happens in one run of `main_pipeline.py`. [conversation_history:1]

---

## 🧱 Architecture

The pipeline is logically split into three stages:

### Stage 1 – Topic → Script (JSON)

- Input: A topic and desired video length (short / medium / long / ultra).  
- Output: A JSON script saved under `scripts/`, for example:  
  - `scripts/how_Perceptron_Model_medium_script.json`  
- The script contains:
  - Scenes with titles/concepts.
  - Narration text.
  - High-level structure for the explainer. [conversation_history:1]

### Stage 2 – Script → Blueprint (JSON)

- Input: The script JSON from Stage 1.  
- Output: An animation blueprint JSON saved under `blueprints/`, for example:  
  - `blueprints/how_Perceptron_Model_blueprint.json`  
- The blueprint defines:
  - A storyboard of scenes.
  - Elements per scene (text blocks, labels, concepts).
  - Hints about visual structure (flows, comparisons, mechanisms, etc.). [conversation_history:1]

### Stage 3 – Blueprint → Manim Video (MP4)

- Input: The blueprint JSON and the topic.  
- Output:
  - A rendered video in Manim’s `media/videos/...` directory.
  - A final MP4 copied into `output/`, for example:
    - `output/how_Perceptron_Model_FINAL.mp4`  
- Uses a custom Manim `Scene` (for example, `UniversalGeneratedScene`) that:
  - Parses the blueprint.
  - Detects the topic category from the topic text.
  - Chooses appropriate **topic-specific animations** (neural nets, rockets, etc.).
  - Falls back to generic explainer layouts when no special handler is found. [conversation_history:1]

---

## 🌟 Features

### 1. Fully Automated 3-Stage Pipeline

- From a plain topic, the system:
  - Generates a script.
  - Generates a blueprint.
  - Renders an MP4 explainer video.
- No manual editing of scenes is required once the system is set up. [conversation_history:1]

### 2. Topic-Aware Animations

Stage 3 includes logic to detect what kind of topic it is (by keywords in the topic string) and pick specialized animations. Typical mappings: [conversation_history:1]

- **Neural Network / Perceptron / Deep Learning topics**  
  - Example keywords: `neural`, `neuron`, `perceptron`, `deep learning`, `cnn`, `rnn`.  
  - Animation:
    - Multi-layer network with input, hidden, and output layers.
    - Neurons as circles arranged in columns.
    - Lines (weights) between layers.
    - Signals flowing layer by layer from left to right.

- **Rocket / Space / Thrust topics**  
  - Example keywords: `rocket`, `launch`, `thrust`, `propulsion`.  
  - Animation:
    - Rocket drawn with body, nose cone, fins, and window.
    - Ground line at the bottom of the screen.
    - Countdown (`3`, `2`, `1`, 🚀).
    - Thrust flames under the rocket.
    - Rocket moving upward with smoke trail.

- **Other optional topic classes (if implemented in your file)**  
  - Blockchain: chained blocks with hash-like lines inside each block.  
  - DNA: a double helix with base-pair connectors.  
  - Trees/Graphs: nodes and edges forming a binary tree, highlighted in traversal order.  
  - Sorting: a row of value bars swapping positions like a sorting algorithm.  
  - Waves: a sine wave oscillating with moving particles along the curve.  
  - Networking: packets (small squares) moving between device icons.  
  - Solar system: planets orbiting a central sun.  

If no topic rule matches, the system uses **generic concept scenes** (title + box + text). [conversation_history:1]

### 3. Rich Visual Design

- Dark, modern background for high contrast.  
- Soft, gradient-like background using translucent circles.  
- Modern title cards:
  - Central text.
  - Underline with glow.
  - Decorative side brackets.  
- Enhanced explainer layouts:
  - Flowcharts with rounded boxes, arrows, and step badges.
  - Layered “architecture” stacks with shadows for depth.
  - Comparison layouts (left vs right panels).
  - Mechanism scenes with “input → process → output”.
  - Bullet lists with checkmarks and highlight bars.  
- Visual effects:
  - Glows and pulses to emphasize active elements.
  - Flash effects on important transitions.
  - Smooth scale and position transitions.
  - Progress bars and training indicators for ML topics. [conversation_history:1]

### 4. Silent by Design (No Voice)

- The current pipeline does **not**:
  - Generate voice-over.
  - Synthesize TTS.
  - Mix background music.  
- All videos are **silent**:
  - Information is delivered via on-screen text and animations.
  - This keeps the system simpler and avoids audio-related dependencies. [conversation_history:1]

---

## 📁 Project Structure

A typical layout looks like: [conversation_history:1]

- `main_pipeline.py` – CLI entry point, orchestrates all three stages.  
- `stage1_script_generator.py` – topic → script JSON.  
- `stage2_blueprint_generator.py` – script → blueprint JSON.  
- `stage3_video_generator.py` – blueprint → MP4 via Manim (`UniversalGeneratedScene`).  
- `scripts/` – Stage 1 generated script JSON files.  
- `blueprints/` – Stage 2 generated blueprint JSON files.  
- `media/` – Manim’s cache (partial movies, images, etc.).  
- `output/` – Final rendered videos (e.g. `*_FINAL.mp4`).  

File names may differ slightly; adjust this section to match your actual project. [conversation_history:1]

---

## 🖥️ Requirements

### 1. System Requirements

- OS: Windows, macOS, or Linux.  
- Python: 3.10 or 3.11 (your logs indicate Python 3.11 on Windows). [conversation_history:1]  
- Disk space: enough for Manim’s `media/` cache and final MP4 outputs.

### 2. Python Dependencies

You should have at least: [conversation_history:1]

- `manim` – core animation engine.  
- `numpy` – numerical operations.  
- `pydub` – used in the project; warns if FFmpeg is missing.  
- An LLM / AI client library (for example, one similar to `g4f`) for Stage 1 & 2 script/blueprint generation.  
- Standard libraries such as `json`, `os`, `re` (bundled with Python).  

Use a `requirements.txt` generated from your working environment so another device can install the same versions. [conversation_history:1]

### 3. FFmpeg & Manim

- Manim requires **FFmpeg** to create video files.  
- On a new device:
  - Install FFmpeg (from official site or package manager).
  - Ensure `ffmpeg` is on the system PATH.  
- On Windows, if FFmpeg is not configured, you may see warnings like:
  - “Couldn’t find ffmpeg or avconv – defaulting to ffmpeg, but may not work”. [conversation_history:1]

---

## 🔁 Setting Up on Another Device

These steps assume a fresh machine.

### 1. Copy or Clone the Project

Either copy the entire project folder or clone from your repository:

```bash
git clone <your-repo-url> video-ai-system
cd video-ai-system



2. Create and Activate a Virtual Environment

python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

3. Install Dependencies
If you already have requirements.txt from your working machine:

pip install -r requirements.txt


ffmpeg -version



How to Run the Pipeline (Step-by-Step)
python main_pipeline.py


You will see an interactive CLI like:

Enter Topic

Example inputs:

how Perceptron Model

How Neural Networks Work

How Rockets Work

The topic string is used:

Select Video Length

The program asks you to choose length:

1 – Short (30–40 seconds)

2 – Medium (60–90 seconds)

3 – Long (2–3 minutes)

4 – Ultra (around 4 minutes

Open the output/ folder.

Play the generated <topic>_FINAL.mp4 file with any video player.
