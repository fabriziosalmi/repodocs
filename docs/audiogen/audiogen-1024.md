# audiogen

AI-Powered Sound Generation & Classification.

- Source: https://github.com/fabriziosalmi/audiogen
- Language: Python
- License: MIT
- Topics: audio, automation, classification, generation, machine-learning, sounds

# 🎵 AudioGen: AI-Powered Sound Generation & Classification 🎶

## 🌟 Overview

**AudioGen** is a powerful and versatile tool that leverages AI and machine learning to generate, classify, and analyze audio.  Whether you're a musician looking for unique soundscapes, a sound engineer needing efficient audio classification, or a developer wanting to integrate audio intelligence into your applications, AudioGen provides an intuitive and customizable platform to bring your sonic visions to life.  Imagine creating custom sound effects for a video game, automatically tagging audio files in a large library, or even generating entirely new musical compositions – AudioGen makes it possible.

## ✨ Key Features

*   🎤 **Sound Generation:**  Generate diverse and original sounds using pre-trained models or your own custom-trained models. Create everything from realistic ambient noises to synthesized instrument sounds, all from Python or a command-line interface.
*   🎚️ **Audio Classification:** Automatically categorize audio files into predefined sound types (e.g., "speech," "music," "nature sounds").  Leverage pre-trained models for immediate use or train your own classifiers for specialized sound recognition tasks.
*   🧠 **Custom Model Training:**  Train your own sound classification models using extracted audio features and your own datasets.  Fine-tune models to achieve optimal accuracy for your specific audio needs.
*   📊 **Advanced Feature Extraction:**  Extract a wide range of audio features (e.g., Chroma STFT, Root Mean Square Energy (RMSE), Spectral Centroid, MFCCs) to gain deeper insights into your audio data.
*   📂 **Data Preparation Tools:**  Organize, tag, and prepare audio datasets for efficient model training and evaluation.  Utilities for splitting audio files, converting formats, and creating balanced datasets.
*   🔧 **Customizable Pipelines:** Tailor every step of the audio processing workflow, from feature extraction parameters to model architectures. Experiment with different configurations to optimize performance and create truly unique audio experiences.
*   🔌 **Seamless Integration:**  Easily integrate AudioGen's capabilities into your existing Python applications, web services, or audio processing pipelines.

## 🛠️ Installation

1.  **Clone the Repository:**

    ```bash
    git clone https://github.com/fabriziosalmi/audiogen.git
    cd audiogen
    ```

2.  **Create a Virtual Environment (Recommended):**

    ```bash
    python3 -m venv venv
    source venv/bin/activate  # or venv\Scripts\activate on Windows
    ```

3.  **Install Dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

## 🚀 Usage

### 🔊 Generate Sounds

#### Command Line Interface (CLI)

Generate a specific sound type directly (e.g. `bass_drum`, `snare_drum`, `hi_hat`, `clap`, `open_hat`, `crash`, `ride`, `rim_shot`, `low_tom`, `mid_tom`, `high_tom`):

```bash
python generate_sound_cli.py bass_drum --output synthesized_bass.wav
```

Or classify an existing audio file using the trained model and generate a matching synthesized hit:

```bash
python generate_sound_cli.py --input_audio path/to/sample.wav --output matching_synth.wav
```

Check the CLI help for all options:

```bash
python generate_sound_cli.py --help
```

#### Python Script

Integrate sound generation and classification directly into your Python code:

[Cut here. The rest is in the README at the source.]
