import subprocess

VOICE_MAP = {
    "en": [
        "voices/en/en_US-lessac-medium.onnx",
        "voices/en/en_US-amy-medium.onnx"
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

    stdout, stderr = process.communicate(text.encode("utf-8"))

    if process.returncode != 0:
        raise RuntimeError(stderr.decode("utf-8", errors="ignore"))
