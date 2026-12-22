import json
from datetime import date


class StudyTracker:
    def __init__(self, file_name="sessions.json"):
        self.file_name = file_name
        try:
            with open(self.file_name, "r", encoding="utf-8") as file:
                self.sessions = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            self.sessions = []

    def save(self):
        with open(self.file_name, "w", encoding="utf-8") as file:
            json.dump(self.sessions, file, ensure_ascii=False, indent=4)

    def add_session(self, topic, minutes):
        session = {
            "date": str(date.today()),
            "topic": topic,
            "minutes": minutes
        }
        self.sessions.append(session)
        self.save()

    def total_minutes(self):
        return sum(session["minutes"] for session in self.sessions)

    def show_sessions(self):
        if not self.sessions:
            print("এখনো কোনো স্টাডি সেশন যোগ করা হয়নি।")
            return
            
        for session in self.sessions:
            print(f"{session['date']} | {session['topic']} | {session['minutes']} মিনিট")


if __name__ == "__main__":
    tracker = StudyTracker()

    while True:
        print("\n--- Study Tracker ---")
        print("1. নতুন session যোগ করো")
        print("2. সব session দেখো")
        print("3. মোট সময় দেখো")
        print("4. বের হও")

        choice = input("তোমার পছন্দ (1-4): ").strip()

        if choice == "1":
            topic = input("কী পড়লে? ").strip()
            try:
                minutes = int(input("কত মিনিট পড়লে? "))
                tracker.add_session(topic, minutes)
                print(f"✅ '{topic}' ({minutes} মিনিট) সফলভাবে সেভ করা হয়েছে!")
            except ValueError:
                print("❌ শুধু সংখ্যা লেখো!")
                
        elif choice == "2":
            tracker.show_sessions()
        elif choice == "3":
            print(f"মোট পড়েছো: {tracker.total_minutes()} মিনিট")
        elif choice == "4":
            print("বিদায়! পড়তে থাকো 📚")
            break
        else:
            print("1 থেকে 4-এর মধ্যে একটা সংখ্যা দাও।")
