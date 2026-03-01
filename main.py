from mlx_audio.tts.utils import load_model
from mlx_audio.tts.generate import generate_audio

model = load_model("mlx-community/Qwen3-TTS-12Hz-0.6B-Base-bf16")
generate_audio(
    model=model,
    text="วันนี้ท้องฟ้าโปร่งและมีลมเย็นพัดผ่านเบา ๆ ทำให้บรรยากาศรอบตัวดูสดใสกว่าทุกวัน ฉันนั่งจิบกาแฟร้อนอยู่ริมหน้าต่าง มองดูผู้คนเดินผ่านไปมาอย่างเร่งรีบ แต่ในใจกลับรู้สึกสงบอย่างประหลาด เสียงนกร้องและแสงแดดอ่อน ๆ ช่วยเตือนให้ฉันหยุดคิดเรื่องวุ่นวายชั่วคราว และหันมาใส่ใจกับช่วงเวลาปัจจุบันมากขึ้น บางครั้งความสุขก็ไม่ได้มาจากสิ่งยิ่งใหญ่ หากแต่มาจากช่วงเวลาธรรมดาที่เราเลือกจะมองเห็นคุณค่าของมัน",
    ref_audio="santa.wav",
streaming=True,
    ref_text="Your toy is awake. The AI elves are working locally, and Santa's workshop is officially running on localhost",
    file_prefix="test_audio2",
)
