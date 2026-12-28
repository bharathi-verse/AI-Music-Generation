import os
import glob
import json
import numpy as np
import pretty_midi
import tensorflow as tf

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout

# Dataset path
DATASET_PATH = "dataset"

# Training settings
SEQUENCE_LENGTH = 50
MAX_FILES = 250
MAX_SEQUENCES = 50000

# Find MIDI files
midi_files = glob.glob(
    os.path.join(DATASET_PATH, "**", "*.mid"),
    recursive=True
)

midi_files += glob.glob(
    os.path.join(DATASET_PATH, "**", "*.midi"),
    recursive=True
)

midi_files = midi_files[:MAX_FILES]

print("MIDI files found:", len(midi_files))

# Extract notes
all_notes = []

for file in midi_files:
    try:
        midi = pretty_midi.PrettyMIDI(file)

        notes = []

        for instrument in midi.instruments:
            if not instrument.is_drum:
                for note in instrument.notes:
                    notes.append((note.start, note.pitch))

        notes.sort()

        pitches = [pitch for _, pitch in notes]

        all_notes.extend(pitches)

        print("Processed:", os.path.basename(file))

    except Exception as e:
        print("Skipped:", file)

print("Total notes:", len(all_notes))

# Prepare training sequences
X = []
y = []

for i in range(0, len(all_notes) - SEQUENCE_LENGTH, 5):

    X.append(all_notes[i:i + SEQUENCE_LENGTH])

    y.append(all_notes[i + SEQUENCE_LENGTH])

    if len(X) >= MAX_SEQUENCES:
        break

X = np.array(X)
y = np.array(y)

print("Training sequences:", len(X))

# Create LSTM model
model = Sequential([
    Embedding(input_dim=128, output_dim=64),
    LSTM(128),
    Dropout(0.2),
    Dense(128, activation="softmax")
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# Train model
model.fit(
    X,
    y,
    epochs=10,
    batch_size=128,
    validation_split=0.1
)

# Save trained model
os.makedirs("ai_model", exist_ok=True)

model.save("ai_model/music_lstm.keras")

# Save last notes for generation
with open("ai_model/seed_notes.json", "w") as f:
    json.dump(all_notes[-SEQUENCE_LENGTH:], f)

print("LSTM MODEL TRAINED AND SAVED SUCCESSFULLY!")