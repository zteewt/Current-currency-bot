import logging
import os
import asyncio
import numpy as np
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, CallbackQueryHandler
from parsing import parsing
from datetime import date

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

parse = parsing()

async def echo(update, context):
    text1 = "Я тебя пока что не понимаю потому что мой разраб еще не научил меня базарить"
    text2 = "Я могу пока что только выводить валюту с помощью /currency"
    texts = [text1, text2]
    for text in texts:
        await context.bot.send_message(chat_id=update.effective_chat.id, text=text)
        await asyncio.sleep(2.5)

async def unknown(update, context):
    await context.bot.send_message(chat_id=update.effective_chat.id, text='Я кроме /currency пока ниче не знаю')

async def start(update, context):
    await context.bot.send_message(chat_id=update.effective_chat.id, text='Это бот для вывода списка курса валют к рублю. Чтобы вывести список, напиши /currency')

async def currency(update, context):
    await  context.bot.send_message(chat_id=update.effective_chat.id, text=f'Список курса валют, актуальный на {date.today().strftime("%d.%m.%Y")}')    
    # items_per_page = 10
    # current_page = 1
    # start_idx = (current_page - 1) * items_per_page
    # end_idx = start_idx + items_per_page

    
    keyboard = [[InlineKeyboardButton(row[3], callback_data=row[1])] for row in parse]
    reply_markup = InlineKeyboardMarkup(keyboard)


    await update.message.reply_text(text="Dыбери валюту для получение информации по ней:", reply_markup=reply_markup)
    
async def button(update, _):
    query = update.callback_query
    variant = query.data
    find_elem_arr = np.array(parse)
    finder = np.where(find_elem_arr == variant)

    current_currency = parse[int(finder[0].item(0))]

    await query.answer()

    await query.edit_message_text(text=f"Название валюты: {current_currency[3]}\nЦифровой код: {current_currency[0]}\nБуквенный код: {current_currency[1]}\nЕдиниц: {current_currency[2]}\nКурс: {current_currency[4]} руб.")
        

if __name__ == '__main__':


    TOKEN = os.getenv("API_KEY")

    application = ApplicationBuilder().token(TOKEN).build()
    
    currency_handler = CommandHandler('currency', currency)
    start_handler = CommandHandler('start', start)
    echo_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), echo)
    unknown_handler = MessageHandler(filters.COMMAND, unknown)

    application.add_handler(start_handler)
    application.add_handler(echo_handler)
    application.add_handler(CallbackQueryHandler(button))
    application.add_handler(currency_handler)

    application.add_handler(unknown_handler)
    application.run_polling()