from telethon import TelegramClient, events

# بيانات حسابك من my.telegram.org
api_id = 26695436
api_hash = '163ef2af38471e5471cea59da1f7a094'

# IDs القنوات
source_channel = -1002048583644  # القناة المصدر
target_channel = -1002349487065  # قناتك

# الكلمات الممنوعة
blocked_words = ['تم دفع عمولات']

# إنشاء العميل
client = TelegramClient('forward_session', api_id, api_hash)

@client.on(events.NewMessage(chats=source_channel))
async def handler(event):
    text = event.message.message or ""
    
    # فلترة بناءً على الكلمات الممنوعة
    if any(word in text for word in blocked_words):
        print("تم تجاهل رسالة لوجود كلمة ممنوعة")
        return
    
    # إعادة إرسال الرسالة كما هي
    await client.send_message(target_channel, event.message)

print("البوت شغال... استقبل رسائل جديدة")
client.start()
client.run_until_disconnected()
