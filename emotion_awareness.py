import tkinter as tk
from tkinter import messagebox
import json
from datetime import datetime

class EmotionDetector:
    def __init__(self):
        self.emotion_keywords = {
            "happy": ["happy", "excited", "motivated", "confident"],
            "stressed": ["stressed", "overwhelmed", "pressure", "tense"],
            "tired": ["tired", "exhausted", "sleepy", "fatigued"],
            "sad": ["sad", "low", "depressed", "down"],
            "focused": ["focused", "calm", "clear", "productive"],
            "confused": ["confused", "i don't know", "dont know", "not sure", "unclear"]
        }

    def detect_emotion(self, text):
        text = text.lower()
        scores = {emotion: 0 for emotion in self.emotion_keywords}

        for emotion, keywords in self.emotion_keywords.items():
            for word in keywords:
                if word in text:
                    scores[emotion] += 1

        detected = max(scores, key=scores.get)
        return detected if scores[detected] > 0 else "neutral"

class StudentProfile:
    def __init__(self, name):
        self.name = name
        self.energy = 70
        self.stress = 30
        self.focus = 60
        self.history = []

    def update_state(self, emotion):
        if emotion == "happy":
            self.energy += 10
            self.focus += 10
            self.stress -= 5
        elif emotion == "stressed":
            self.stress += 15
            self.focus -= 10
        elif emotion == "tired":
            self.energy -= 15
            self.focus -= 10
        elif emotion == "sad":
            self.energy -= 5
            self.focus -= 15
        elif emotion == "focused":
            self.focus += 15
        elif emotion == "confused":
            self.focus -= 10
            self.stress += 5

        self.energy = min(max(self.energy, 0), 100)
        self.stress = min(max(self.stress, 0), 100)
        self.focus = min(max(self.focus, 0), 100)

        self.history.append({
            "time": datetime.now().isoformat(),
            "emotion": emotion,
            "energy": self.energy,
            "stress": self.stress,
            "focus": self.focus
        })

class StudyPlanner:
    def generate_plan(self, profile, emotion):
        if emotion == "confused":
            return [
                "Revise basic concepts",
                "Watch explainer videos",
                "Write doubts and questions"
            ]
        elif profile.stress > 70:
            return ["Meditation", "Light revision"]
        elif profile.energy < 40:
            return ["Take a break", "Easy topic study"]
        elif profile.focus > 70:
            return ["Deep study session", "Practice problems"]
        else:
            return ["Moderate study", "Revise notes"]

class StudyAnalytics:
    def productivity_score(self, profile):
        return round(
            profile.energy * 0.3 +
            profile.focus * 0.5 -
            profile.stress * 0.2, 2
        )

    def burnout_risk(self, profile):
        return profile.stress > 80 and profile.energy < 30

root = tk.Tk()
root.title("Emotion-Aware Study Planner")
root.geometry("500x500")

detector = EmotionDetector()
planner = StudyPlanner()
analytics = StudyAnalytics()
profile = None

def create_profile():
    global profile
    name = name_entry.get()
    if not name:
        messagebox.showerror("Error", "Enter your name")
        return
    profile = StudentProfile(name)
    messagebox.showinfo("Welcome", f"Welcome {name}!")

def generate_plan():
    if not profile:
        messagebox.showerror("Error", "Create profile first")
        return

    text = emotion_text.get("1.0", tk.END)
    emotion = detector.detect_emotion(text)
    profile.update_state(emotion)

    plan = planner.generate_plan(profile, emotion)
    score = analytics.productivity_score(profile)

    result_label.config(
        text=f"Emotion: {emotion.upper()}\n\n" +
             "\n".join(plan) +
             f"\n\nEnergy: {profile.energy} | Focus: {profile.focus} | Stress: {profile.stress}\n"
             f"Productivity Score: {score}"
    )

    if analytics.burnout_risk(profile):
        messagebox.showwarning("Warning", "Burnout risk detected!")

def save_data():
    if profile:
        with open("study_data.json", "w") as f:
            json.dump(profile.history, f, indent=4)
        messagebox.showinfo("Saved", "Data saved successfully")

tk.Label(root, text="Enter Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Button(root, text="Create Profile", command=create_profile).pack(pady=5)

tk.Label(root, text="How are you feeling?").pack()
emotion_text = tk.Text(root, height=4, width=40)
emotion_text.pack()

tk.Button(root, text="Generate Study Plan", command=generate_plan).pack(pady=5)
tk.Button(root, text="Save Data", command=save_data).pack(pady=5)

result_label = tk.Label(root, text="", justify="left")
result_label.pack(pady=10)

root.mainloop()
