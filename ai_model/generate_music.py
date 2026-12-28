
import json
import numpy as np
import pretty_midi
import tensorflow as tf

MODEL_PATH = "ai_model/music_lstm.keras"
SEED_PATH = "ai_model/seed_notes.json"

# Load trained model
model = tf.keras.models.load_model(MODEL_PATH)

# Load starting notes
with open(SEED_PATH, "r") as f:
    seed_notes = json.load(f)

sequence = seed_notes[-50:]
generated_notes = list(sequence)

# Generate new notes
for _ in range(300):

    X = np.array(sequence[-50:]).reshape(1, 50)

    predictions = model.predict(X, verbose=0)[0]

    # Temperature sampling
    temperature = 0.8

    predictions = np.log(predictions + 1e-8) / temperature
    predictions = np.exp(predictions)
    predictions = predictions / np.sum(predictions)

    next_note = np.random.choice(128, p=predictions)

    generated_notes.append(int(next_note))

    sequence.append(int(next_note))

# Create MIDI
midi = pretty_midi.PrettyMIDI()

instrument = pretty_midi.Instrument(program=0)

time = 0.0

for pitch in generated_notes[-300:]:

    note = pretty_midi.Note(
        velocity=90,
        pitch=int(pitch),
        start=time,
        end=time + 0.4
    )

    instrument.notes.append(note)

    time += 0.4

midi.instruments.append(instrument)

midi.write("generated_music/ai_lstm_music.mid")

print("AI music generated successfully!")
print("Saved: generated_music/ai_lstm_music.mid")
