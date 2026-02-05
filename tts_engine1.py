import subprocess
import os

VOICE_MAP = {
    "en": [
        "voices/en/en_US-lessac-medium.onnx",
        "voices/en/en_US-amy-medium.onnx"
    ],
    "te": [
        "voices/te/te_IN-ananth-medium.onnx",
        "voices/te/te_IN-sruthi-medium.onnx"
    ],
    "sa": [
        "voices/sa/sa_IN-vakyansh-medium.onnx",
        "voices/sa/sa_IN-vakyansh-female.onnx"
    ]
}

def synthesize(text, lang, voice_idx, speed, out_file):
    length_scale = {
        0.5: 2.0,
        1.0: 1.0,
        1.5: 0.75,
        2.0: 0.5
    }.get(speed, 1.0)

    model = VOICE_MAP[lang][voice_idx]

    # 🔒 Safety checks (NOW in correct scope)
    if not os.path.exists(model):
        raise FileNotFoundError(f"Missing model file: {model}")

    json_cfg = model + ".json"
    if not os.path.exists(json_cfg):
        raise FileNotFoundError(f"Missing Piper config: {json_cfg}")

    cmd = [
        "piper",
        "--model", model,
        "--output_file", out_file,
        "--length-scale", str(length_scale)
    ]

    process = subprocess.Popen(
    cmd,
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)

process.communicate(text.encode("utf-8"))
    
    # Important: newline to terminate stream
process.communicate(text.strip() + "\n")
