
import argparse
import json
import os
import sys
import time

import joblib
import librosa
import numpy as np
import serial
import paho.mqtt.client as mqtt
from scipy.signal import butter, lfilter

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "ml"))
)

from feature_extraction import SAMPLE_RATE, N_MFCC


WINDOW_SECONDS = 5
WINDOW_SAMPLES = SAMPLE_RATE * WINDOW_SECONDS
FRAME_SAMPLES = 512
FRAME_BYTES = FRAME_SAMPLES * 2
FRAME_HEADER = b"\xA5\x5A"


def highpass_filter(y, sr, cutoff=100, order=4):
    b, a = butter(order, cutoff / (sr / 2), btype="high")
    return lfilter(b, a, y)


def features_from_samples(samples):
    # Keep preprocessing identical to training.
    y = np.asarray(samples, dtype=np.float32) / 32768.0
    y = highpass_filter(y, SAMPLE_RATE)

    mfcc = librosa.feature.mfcc(
        y=y,
        sr=SAMPLE_RATE,
        n_mfcc=N_MFCC,
    )

    return np.concatenate(
        [np.mean(mfcc, axis=1), np.std(mfcc, axis=1)]
    ).reshape(1, -1)


def read_exact(ser, count):
    """Read exactly count bytes or raise an error on timeout."""
    chunks = bytearray()

    while len(chunks) < count:
        part = ser.read(count - len(chunks))

        if not part:
            raise TimeoutError(
                f"Serial timeout: received {len(chunks)}/{count} bytes"
            )

        chunks.extend(part)

    return bytes(chunks)



def read_audio_frame(ser):
    """Read marker, sample count, then exactly that many PCM samples."""
    previous = None

    while True:
        current = ser.read(1)

        if not current:
            raise TimeoutError("No serial data received from ESP32")

        byte = current[0]

        if previous == 0xA5 and byte == 0x5A:
            count_bytes = read_exact(ser, 2)
            count = int.from_bytes(count_bytes, "little")

            if count == 0 or count > 512:
                previous = None
                continue

            payload = read_exact(ser, count * 2)
            return np.frombuffer(payload, dtype="<i2").copy()

        previous = byte



def resolve_label(predicted_class, labels):
    """Map the model's predicted class to its display label."""
    if isinstance(predicted_class, (int, np.integer)):
        idx = int(predicted_class)
        if 0 <= idx < len(labels):
            return labels[idx]

    # Also support models trained with string class labels.
    return str(predicted_class)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--serial_port", required=True)
    parser.add_argument("--baud", type=int, default=921600)
    parser.add_argument("--broker", default="localhost")
    parser.add_argument("--port", type=int, default=1883)
    parser.add_argument("--model", default="../ml/model")
    parser.add_argument("--node", default="node1")
    args = parser.parse_args()

    model_dir = os.path.abspath(args.model)
    model_path = os.path.join(model_dir, "model.pkl")
    labels_path = os.path.join(model_dir, "labels.json")

    if not os.path.isfile(model_path) or not os.path.isfile(labels_path):
        raise FileNotFoundError(
            f"Model files not found in {model_dir}. "
            "Train the model first."
        )

    model = joblib.load(model_path)

    with open(labels_path, encoding="utf-8") as f:
        labels = json.load(f)

    topic = f"perimeter/{args.node}/alert"

    # Establish MQTT first so failures are caught before processing audio.
    client = mqtt.Client()
    client.connect(args.broker, args.port, keepalive=60)
    client.loop_start()

    ser = None

    try:
        ser = serial.Serial(
            args.serial_port,
            args.baud,
            timeout=2,
        )

        # Opening a USB serial port may reset the ESP32.
        time.sleep(2)
        ser.reset_input_buffer()

        print(f"Serial: {args.serial_port} @ {args.baud}")
        print(f"Audio window: {WINDOW_SECONDS} seconds")
        print(f"MQTT topic: {topic}")
        print("Listening for audio frames...")

        buffer = np.empty(0, dtype=np.int16)

        while True:
            frame = read_audio_frame(ser)
            buffer = np.concatenate((buffer, frame))

            if len(buffer) >= WINDOW_SAMPLES:
                window = buffer[:WINDOW_SAMPLES]
                buffer = buffer[WINDOW_SAMPLES:]

                features = features_from_samples(window)

                predicted_class = model.predict(features)[0]
                probabilities = model.predict_proba(features)[0]

                classes = list(model.classes_)
                class_index = classes.index(predicted_class)

                label = resolve_label(predicted_class, labels)
                confidence = float(probabilities[class_index])

                payload = {
                    "event": label,
                    "confidence": round(confidence, 3),
                    "timestamp": time.time(),
                }

                info = client.publish(
                    topic,
                    json.dumps(payload),
                    qos=0,
                )

                info.wait_for_publish(timeout=3)

                print(
                    f"Published: {json.dumps(payload)}"
                    if info.is_published()
                    else f"WARNING: MQTT publish not confirmed: {payload}"
                )

    except KeyboardInterrupt:
        print("\nStopped.")

    except (serial.SerialException, TimeoutError) as exc:
        print(f"Audio serial error: {exc}", file=sys.stderr)
        raise

    finally:
        if ser is not None and ser.is_open:
            ser.close()

        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()
