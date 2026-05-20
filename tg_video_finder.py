# Ishga tushirishdan oldin: pip install requests
import requests
import re

print("🤖 Telegram Kanal Video Link Topuvchi")
channel = input("Kanal nomini kiriting (masalan: uztg_reels yoki kanalingiz): ").replace("@", "")
post_id = input("Post raqamini kiriting (masalan: 124): ")

url = f"https://t.me/{channel}/{post_id}?embed=1"

try:
    response = requests.get(url)
    if response.ok:
        # HTML ichidan video tegi va uning manbasini qidirish
        video_src = re.search(r'<video[^>]*src="([^"]+)"', response.text)
        if video_src:
            print("\n🚀 Video yuklab olish havolasi topildi:")
            print(video_src.group(1))
        else:
            print("❌ Bu postda video topilmadi yoki kanal yopiq!")
    else:
        print("❌ Kanal yoki post topilmadi.")
except Exception as e:
    print(f"⚠️ Muammo yuz berdi: {e}")