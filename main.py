import telebot
from telebot import types
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import os

# ⚠️ ضع التوكن الخاص بك هنا
TOKEN = '8766874946:AAEsh6p8e_77nNb89RXdGLvYPjOda_NKJWs'
bot = telebot.TeleBot(TOKEN)

# خادم ويب وهمي لإقناع السيرفر أن البوت عبارة عن موقع ونضمن تشغيله
class DummyServer(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"Bot is running 24/7 successfully!")

def run_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(('0.0.0.0', port), DummyServer)
    server.serve_forever()

# --- أوامر البوت والأزرار ---
@bot.message_handler(commands=['start'])
def welcome(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn1 = types.InlineKeyboardButton("📜 قائمة الأوامر", callback_data="cmds")
    btn2 = types.InlineKeyboardButton("🛠️ الدعم الفني", callback_data="support")
    markup.add(btn1, btn2)
    bot.reply_to(message, "أهلاً بك يا غالي في البوت الخاص بي! اختر من الأزرار المتاحة أدناه:", reply_markup=markup)

@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.reply_to(message, "💡 هذا البوت مخصص لتنفيذ الأوامر وتجربة الأزرار التفاعلية.\nاضغط /start للبدء.")

@bot.message_handler(commands=['settings'])
def settings_cmd(message):
    bot.reply_to(message, "⚙️ قسم الإعدادات قيد التطوير حالياً.")

@bot.callback_query_handler(func=lambda call: True)
def handle_buttons(call):
    if call.data == "cmds":
        bot.send_message(call.message.chat.id, "📚 الأوامر المتاحة في البوت حالياً هي:\n/start - بدء التشغيل\n/help - الدعم والمساعدة\n/settings - الإعدادات")
    elif call.data == "support":
        bot.send_message(call.message.chat.id, "👨‍💻 للتواصل مع المطور، أرسل رسالتك هنا وسيتم الرد عليك قريباً.")
    bot.answer_callback_query(call.id)

# تشغيل السيرفر الوهمي والبوت معاً
if __name__ == '__main__':
    threading.Thread(target=run_server, daemon=True).start()
    print("⚡ البوت جاهز للانطلاق على السيرفر...")
    bot.infinity_polling()
