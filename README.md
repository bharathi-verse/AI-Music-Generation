# 🎵 AI Music Generation Studio

An AI-powered music generation application that creates original music using Deep Learning, LSTM networks, MIDI processing, and multiple musical instruments.

The project combines AI-based music generation with a professional Streamlit interface, allowing users to generate, listen to, and manage their music.

## ✨ Features

- 🎹 **AI Music Generation** – Generate music using an LSTM deep learning model.
- 🎼 **Procedural Music Generation** – Create melodies using algorithmic generation.
- 🎸 **Multiple Instruments** – Support for Piano, Electric Piano, Guitar, Violin, Cello, Trumpet, Flute, and Synth Lead.
- 🎧 **Audio Playback** – Listen to generated music inside the application.
- 💾 **Music Library** – Save and access generated music.
- 📥 **Download Support** – Download generated music files.
- 📊 **Dashboard** – Professional dashboard to access the application's features.
- 🎨 **Streamlit UI** – User-friendly music studio interface.

## 🛠️ Technologies Used

- Python
- TensorFlow
- Keras
- LSTM (Long Short-Term Memory)
- Streamlit
- NumPy
- PrettyMIDI
- FluidSynth
- SoundFont
- MIDI and WAV Audio Processing

## 🧠 AI Model

This project uses an LSTM-based neural network to learn musical patterns from MIDI files.

The model is trained using the MAESTRO MIDI dataset. It learns note sequences and generates new musical sequences based on the patterns learned during training.

The application also provides procedural music generation as an additional generation mode.

## 📂 Project Structure

```text
AI-Music-Generation/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── ai_model/
│   ├── train_lstm.py
│   ├── generate_music.py
│   └── lstm_generator.py
│
├── soundfonts/
│   └── MuseScore_General.sf2
│
├── generated_music/
│
└── dataset/
```

*Note: The dataset, trained model files, and SoundFont may need to be downloaded or configured separately.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/AI-Music-Generation.git
```

### 2. Open the Project Folder

```bash
cd AI-Music-Generation
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```powershell
.\venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure FluidSynth

Install FluidSynth and configure its shared library and SoundFont file for your operating system.

Make sure the application can access the required SoundFont.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🎹 Supported Instruments

- Acoustic Piano
- Electric Piano
- Nylon Guitar
- Steel Guitar
- Violin
- Cello
- Trumpet
- Flute
- Synth Lead

## 📊 Dataset

The project uses the **MAESTRO MIDI Dataset** for training the LSTM music generation model.

Dataset: https://magenta.tensorflow.org/datasets/maestro

Download and configure the dataset in the `dataset/` directory before training.

## 🚀 Future Improvements

- Multi-instrument AI composition
- Advanced music generation models
- Genre-based music generation
- Improved music customization
- More musical instruments
- Cloud deployment

## 👨‍💻 Author

**Bharathi Selvan T**

AI & Data Science Student

## ⭐ Acknowledgement

Thanks to the TensorFlow, Streamlit, MAESTRO Dataset, PrettyMIDI, and FluidSynth communities for their tools and resources.

---

⭐ If you like this project, consider giving it a star on GitHub!
