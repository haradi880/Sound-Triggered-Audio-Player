
# 🎤 Sound-Triggered Audio Player

This project listens to microphone input and plays a random sound whenever a loud noise (like a clap) is detected.

## 🚀 Features
- Real-time microphone input monitoring
- Detects loud sounds using volume threshold
- Plays a random `.wav` or `.mp3` file
- Cooldown system to prevent spam triggering
- Debug volume output for tuning sensitivity

---

## 📂 Project Structure

```

project/
│── main.py
│── requirements.txt
│── sounds/
│    ├── sound1.mp3
│    ├── sound2.wav
│    └── ...

````

---

## ⚙️ Installation

1. Clone or download this project

2. Install dependencies:
```bash
pip install -r requirements.txt
````

3. Make sure you have a `sounds/` folder with audio files inside.

---

## ▶️ Usage

Run the script

Then:

* Clap or make a loud sound near your microphone
* A random sound will play 🎵

---

## 🔧 Configuration

Inside the script:

```python
THRESHOLD = 25      # Sensitivity (lower = more sensitive)
COOLDOWN = 1.0      # Delay between triggers (seconds)
```

Adjust these values based on your environment.

---

## 🧪 Debugging

The script prints live volume levels:

```
Volume: 12.345
Volume: 30.876
```

Use this to tune your `THRESHOLD`.

---

## ⚠️ Notes

* Make sure your microphone is working properly
* Works best in a quiet environment
* Too low threshold may cause false triggers

---

## 💡 Future Ideas

* Add GUI (Tkinter / PyQt)
* Add different triggers (voice commands)
* Train a sound classifier (clap vs noise)
* Add LED / hardware trigger (for robotics 👀)

---

## 📜 License

Free to use and modify.

