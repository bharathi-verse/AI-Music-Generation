import os
import json
import numpy as np
import pretty_midi
import tensorflow as tf


def generate_lstm_music(
    output_path="generated_music/ai_lstm_music.mid",
    notes_to_generate=300,
    temperature=0.8
):
    model = tf.keras.models.load_model(
        "ai_model/music_lstm.keras"
    )

    with open("ai_model/seed_notes.json", "r") as f:
        seed_notes = json.load(f)

    sequence = seed_notes[-50:]
    generated = []

    for _ in range(notes_to_generate):

        x = np.array(sequence[-50:]).reshape(1, 50)

        prediction = model.predict(x, verbose=0)[0]

        prediction = np.log(prediction + 1e-8) / temperature
        prediction = np.exp(prediction)
        prediction /= prediction.sum()

        next_note = int(np.random.choice(128, p=prediction))

        sequence.append(next_note)
        generated.append(next_note)

    midi = pretty_midi.PrettyMIDI()
    instrument = pretty_midi.Instrument(program=0)

    time = 0.0

    for pitch in generated:

        note = pretty_midi.Note(
            velocity=90,
            pitch=pitch,
            start=time,
            end=time + 0.35
        )

        instrument.notes.append(note)
        time += 0.4

    midi.instruments.append(instrument)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    midi.write(output_path)

    return output_path