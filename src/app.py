import telebot
import base
import api

# ====================== Top 10 Movies ======================

top10 = "1. Oppenheimer\n2. Dune: Part Two\n3. Killers of the Flower Moon\n4. The Holdovers\n5. Poor Things\n6. Barbie\n7. Past Lives\n8. Anatomy of a Fall\n9. The Zone of Interest\n10. Spider-Man: Across the Spider-Verse"

# ====================== Create Bot ======================

bot = telebot.TeleBot(base.TOKEN)

print("Create Bot")

# ====================== Start Command ======================

@bot.message_handler(commands=['start'])
def start(message):
    print("start")
    bot.send_message(message.chat.id, text="خوش اومدید به بات من...")

# ====================== Movie by ID Command ======================

@bot.message_handler(commands=['id'])
def movie_id(message):
    print("Movie Id")
    msg = bot.send_message(message.chat.id, text='آیدی فیلمو بده:')
    bot.register_next_step_handler(msg, movie_id)

def movie_id(message):
    title, country, year, imdb_rating = api.get_info_by_id(message.text)
    info = f"Name: {title}\nCountry: {country}\nYear: {year}\nImdb Rating: {imdb_rating}"
    bot.send_message(message.chat.id, text=info)   

# ====================== Movie by Name Command ======================

@bot.message_handler(commands=['moviename'])
def movie_name(message):
    print("Movie Name")
    msg = bot.send_message(message.chat.id, text='اسم فیلمو بگو:')
    bot.register_next_step_handler(msg, movie_name)

# ====================== Menu Command ======================

@bot.message_handler(commands=['menu'])
def show_menu(message):
    markup = telebot.types.InlineKeyboardMarkup()
    btn1 = telebot.types.InlineKeyboardButton(text="اسم فیلم رو بده:", callback_data='movie_name')
    btn2 = telebot.types.InlineKeyboardButton(text='لیست 10 تا از بهترین ها:', callback_data='top10')
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, text='یک گزینه انتخاب کن...', reply_markup=markup)

# ====================== Callback Handler ======================

@bot.callback_query_handler(func=lambda call:True)
def process_menu(call):
    if call.data == "movie_name":
        msg = bot.send_message(call.message.chat.id, text="اسم فیلمو بده:")
        bot.register_next_step_handler(msg, movie_name)

    elif call.data == "top10":
        bot.send_message(call.message.chat.id, text=top10)

def movie_name(message):
    title, country, year, imdb_rating = api.get_info_by_movie_name(message.text)
    info = f"Name: {title}\nCountry: {country}\nYear: {year}\nImdb Rating: {imdb_rating}"
    bot.send_message(message.chat.id, text=info)

# ====================== Run the Bot ======================

if __name__ == "__main__":
    bot.infinity_polling()

