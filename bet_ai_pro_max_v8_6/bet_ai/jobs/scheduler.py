import logging
from apscheduler.schedulers.background import BackgroundScheduler
from telegram.ext import Application, CommandHandler, CallbackQueryHandler
from bet_ai.config import TELEGRAM_TOKEN, AUTO_INTERVAL_MIN
from bet_ai.telegram.handlers import start, on_callback
from bet_ai.express.builder import build_top_expresses
logging.basicConfig(level=logging.INFO)
def _auto_panamatch():
    try:
        build_top_expresses(); logging.info('[auto] panamatch built')
    except Exception:
        logging.exception('panamatch failed')
def run():
    sch = BackgroundScheduler()
    sch.add_job(_auto_panamatch,'interval',minutes=max(15, AUTO_INTERVAL_MIN),id='panamatch')
    sch.start()
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CallbackQueryHandler(on_callback))
    app.run_polling(close_loop=False)
if __name__=='__main__': run()
