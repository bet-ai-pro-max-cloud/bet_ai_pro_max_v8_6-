from telegram import InlineKeyboardMarkup,InlineKeyboardButton
def main_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton('⏱ Entry Analyzer',callback_data='entry_1'), InlineKeyboardButton('🧩 Панамачи',callback_data='panamatch')],
        [InlineKeyboardButton('📨 Парсить каналы',callback_data='parse')],
    ])
