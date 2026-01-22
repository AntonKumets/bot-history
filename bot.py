from telebot import TeleBot
from logic import *
from config import *
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

bot = TeleBot(token)

db = History("rulers.db")
db.create_tables()
db.fill_rulers()
db.fill_pictures()


def gen_markup():
    markup = InlineKeyboardMarkup()
    markup.row_width = 5
    markup.add(InlineKeyboardButton("Рюриковичи", callback_data="rurik"))
    markup.add(InlineKeyboardButton("Годуновы", callback_data="godunov"))
    markup.add(InlineKeyboardButton("Шуйские", callback_data="shuyskie"))
    markup.add(InlineKeyboardButton("Самозванцы", callback_data="samozvancy"))
    markup.add(InlineKeyboardButton("Романовы", callback_data="romanovy"))
    return markup

@bot.message_handler(commands=['start'])
def start_command(message):
    bot.send_message(
        message.chat.id,
        """Привет! Это бот про историю России. Через него ты узнаешь про всех правителей в истории нашей страны, начиная с Ивана III и заканчивая Февральской революции
Нажимай на нужную династию, чтобы посмотреть всех её правителей! 
""",
        reply_markup=gen_markup())

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    dynasty_map = {
        "rurik": "Рюриковичи",
        "godunov": "Годуновы",
        "shuyskie": "Шуйские",
        "samozvancy": "Самозванец",
        "romanovy": "Романовы"
    }

    dynasty = dynasty_map.get(call.data)

    bot.answer_callback_query(call.id)

    if dynasty is None:
        return

    rulers = db.get_rulers_by_dynasty(dynasty)

    for name, years, picture_path in rulers:
        caption = name + " (" + years + ")"
        if picture_path and os.path.exists(picture_path):
            try:
                photo = open(picture_path, "rb")
                bot.send_photo(call.message.chat.id, photo, caption=caption)
                photo.close()
            except:
                bot.send_message(call.message.chat.id, caption)
        else:
            bot.send_message(call.message.chat.id, caption)

bot.infinity_polling(none_stop=True)
