# Nasi ayam, a 62 second ink-and-paint film

Vertical 1080x1920, 30 fps, no text and no voice. Everything is made by the code here: models, shaders, camera, score and cooking sounds.

- `shaders.py` the look: banded light, feathered ink shadow, drawn outlines, painted reflections
- `engine.py` small OpenGL renderer (runs on a CPU through Mesa)
- `assets.py` procedural models
- `shots.py` the 18 shots, timed in beats (90 BPM, one beat = 20 frames)
- `audio.py` score and foley
- `render.py` contact sheets and frames, `final.sh` full-quality frames

## Rebuild

    pip install numpy scipy pillow moderngl scikit-image pedalboard soundfile
    ./final.sh frames
    SAMPLES=samples python3 audio.py mix.wav
    ffmpeg -framerate 30 -i frames/%05d.jpg -i mix.wav -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a aac -b:a 320k out.mp4

`SAMPLES` is a folder holding the unpacked npm packages `tonejs-instrument-<name>-mp3` as `<name>/package/`, for guitar-nylon, guitar-acoustic, harp, cello, contrabass, flute, violin and harmonium.

The cooking order follows Che Nom's nasi ayam goreng: https://resepichenom.com/resepi/nasi-ayam-sedap

## Credit

Instrument recordings: tonejs-instruments, CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/). The licence asks for credit wherever the film is posted.
