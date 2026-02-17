from pyscript import document, when #type:ignore
from js import window #type:ignore
# --- 1. คลาสแม่ (Nature) ---
class Natural:
    def __init__(self):
        self.sound_text = ""
        self.display_text = ""

    def make_noise(self):
        # สั่งให้ Browser พูด (Speech Synthesis)
        if self.sound_text:
            utterance = window.SpeechSynthesisUtterance.new(self.sound_text)
            utterance.lang = "th-TH"
            window.speechSynthesis.speak(utterance)
        return self.display_text
    
# --- 2. คลาสลูก (เสียงธรรมชาติต่างๆ) ---
class Wind(Natural):
    def __init__(self):
        self.sound_text = "วู้ววว วู้ววว วู้ววว"
        self.display_text ="ลมพัดเย็นสบายจัง!"
class Water(Natural):
    def __init__(self):
        self.sound_text = "ซู่ ซู่ ซู๋"
        self.display_text = "น้ำในลำธารกำลังไหลผ่านไป"
class Wave(Natural):
    def __init__(self):
        self.sound_text = "ซ่า ซ่า ซ่า"
        self.display_text = "คลื่นทะเลกระทบฝั่งดังซ่าๆ"
class Rain(Natural):
    def __init__(self):
        self.sound_text = "ซ่า ซ่า เปาะแปะ เปาะแปะ"
        self.display_text = "ฝนกำลังตกหนักเลย!"

@when("click", "#btn_sound")
def play_sound(event):
    # ดึงค่าจากตัวเลือก (Dropdown/Select) ในหน้าเว็บ
    choice = document.getElementById("natural_selector").value
    item = None
    
    if choice == "wind": item = Wind()
    elif choice == "water": item = Water()
    elif choice == "wave": item = Wave()
    elif choice == "rain": item = Rain()
    
    if item:
        # เรียกใช้ฟังก์ชันแสดงเสียงและรับข้อความมาแสดงผล
        result = item.make_noise()
        document.getElementById("output_display").innerText = result