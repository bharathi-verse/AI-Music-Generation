import streamlit as st
import os
import pretty_midi
import fluidsynth
import soundfile as sf
import numpy as np
import random
import tempfile
from datetime import datetime

# ---------------- CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Music Studio",
    page_icon="🎵",
    layout="wide"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "generated_music")
SOUNDFONT_PATH = os.path.join(
    BASE_DIR, "soundfonts", "MuseScore_General.sf2"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

FLUIDSYNTH_BIN = r"C:\Users\Bharathi Selvan T\Downloads\fluidsynth-v2.6.4-win10-x64-cpp11\fluidsynth-v2.6.4-win10-x64-cpp11\bin"

if os.path.isdir(FLUIDSYNTH_BIN):
    os.add_dll_directory(FLUIDSYNTH_BIN)
    os.environ["PATH"] = FLUIDSYNTH_BIN + os.pathsep + os.environ.get("PATH", "")

# ---------------- PROFESSIONAL UI ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #090d1c, #15102b);
    color: white;
}
h1, h2, h3 {
    color: #ffffff !important;
}
p, label {
    color: #d1d5db !important;
}
div.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #2563eb);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 25px;
    font-weight: bold;
}
div.stButton > button:hover {
    background: linear-gradient(90deg, #9333ea, #3b82f6);
}
section[data-testid="stSidebar"] {
    background: #0c1020;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🎵 AI MUSIC STUDIO")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Music Generator", "My Music"]
)

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.title("🎧 AI Music Studio")
    st.subheader("Create your own music with multiple instruments")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Music Engine", "FluidSynth")

    with col2:
        st.metric("Instruments", "10+")

    with col3:
        st.metric("Audio Format", "WAV")

    st.markdown("---")
    st.markdown("### ✨ Welcome to your personal music studio")
    st.write(
        "Compose melodies, select instruments, generate music "
        "and listen to your creations."
    )

    st.info("Go to Music Generator to create your first track.")

# ---------------- MUSIC GENERATOR ----------------

elif page == "Music Generator":

    st.title("🎼 Music Generator")
    st.write("Create a new musical composition.")

    instruments = {
        "Piano": 0,
        "Electric Piano": 4,
        "Nylon Guitar": 24,
        "Steel Guitar": 25,
        "Violin": 40,
        "Cello": 42,
        "Trumpet": 56,
        "Flute": 73,
        "Synth Lead": 80
    }

    col1, col2 = st.columns(2)

    with col1:
        song_name = st.text_input("Song Name", "My First Song")
        instrument_name = st.selectbox(
            "Select Instrument",
            list(instruments.keys())
        )
        bpm = st.slider("Tempo (BPM)", 60, 180, 110)

    with col2:
        genre = st.selectbox(
            "Music Style",
            ["Classical", "Pop", "Jazz", "Cinematic", "Ambient"]
        )
        bars = st.slider("Music Length (Bars)", 4, 16, 8)

    st.markdown("---")

    if st.button("🎵 Generate Music", use_container_width=True):

        if not os.path.exists(SOUNDFONT_PATH):
            st.error("SoundFont file not found! Check soundfonts folder.")
            st.stop()

        with st.spinner("Composing your music..."):

            midi = pretty_midi.PrettyMIDI(initial_tempo=bpm)

            instrument = pretty_midi.Instrument(
                program=instruments[instrument_name]
            )

            scale = [60, 62, 64, 65, 67, 69, 71, 72]

            beat_duration = 60 / bpm
            note_duration = beat_duration

            for i in range(bars * 4):

                pitch = random.choice(scale)

                start = i * note_duration
                end = start + note_duration * 0.85

                note = pretty_midi.Note(
                    velocity=95,
                    pitch=pitch,
                    start=start,
                    end=end
                )

                instrument.notes.append(note)

            midi.instruments.append(instrument)

            safe_name = "".join(
                c for c in song_name if c.isalnum() or c in (" ", "_", "-")
            ).strip() or "My Song"

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{safe_name}_{timestamp}"

            midi_path = os.path.join(
                OUTPUT_DIR, filename + ".mid"
            )
            wav_path = os.path.join(
                OUTPUT_DIR, filename + ".wav"
            )

            midi.write(midi_path)

            audio = midi.fluidsynth(
                fs=22050,
                sf2_path=SOUNDFONT_PATH
            )

            sf.write(wav_path, audio, 22050)

        st.success("Your music has been generated!")

        st.markdown("### 🎧 Listen to your music")

        st.audio(wav_path)

        with open(wav_path, "rb") as file:
            st.download_button(
                "⬇️ Download WAV",
                file,
                file_name=filename + ".wav",
                mime="audio/wav"
            )

        with open(midi_path, "rb") as file:
            st.download_button(
                "⬇️ Download MIDI",
                file,
                file_name=filename + ".mid",
                mime="audio/midi"
            )

# ---------------- MY MUSIC ----------------

elif page == "My Music":

    st.title("🎧 My Music Library")

    files = [
        f for f in os.listdir(OUTPUT_DIR)
        if f.lower().endswith(".wav")
    ]

    if not files:
        st.info("No music generated yet. Visit Music Generator.")
    else:
        for filename in sorted(files, reverse=True):

            st.markdown("---")
            st.subheader("🎵 " + filename)

            file_path = os.path.join(OUTPUT_DIR, filename)

            st.audio(file_path)

            with open(file_path, "rb") as file:
                st.download_button(
                    "Download Track",
                    file,
                    file_name=filename,
                    key=filename
                )