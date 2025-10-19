from telegram import Update
from telegram.ext import ContextTypes
from sqlalchemy import text
from bet_ai.telegram.keyboards import main_menu
from bet_ai.entry.analyzer import analyze_match, ascii_sparkline
from bet_ai.express.builder import build_top_expresses
from bet_ai.visual_mind.db import SessionLocal
async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Bet-AI PRO MAX v8.6 — Entry Graph + Panamatch', reply_markup=main_menu())
async def on_callback(update:Update, context:ContextTypes.DEFAULT_TYPE):
    q=update.callback_query; await q.answer()
    if q.data.startswith('entry_'):
        mid=int(q.data.split('_')[1])
        report=analyze_match(mid)
        spark=ascii_sparkline(report['points'], key='prob_btts')
        txt=(f"📊 Entry Analyzer — match #{mid}\n"
             f"Оптимум входа BTTS: до {report['opt_btts']}′\n"
             f"Оптимум входа Over2.5: до {report['opt_o25']}′\n\n"
             f"Вероятность (минит-график):\n{spark}\n0 — 90′")[:4000]
        await q.edit_message_text(txt)
    elif q.data=='panamatch':
        res=build_top_expresses()
        if not res: await q.edit_message_text('Недостаточно сигналов для экспресса.'); return
        lines=[]
        for i,b in enumerate(res,1):
            legs='\n'.join([f"{l['market']} @ {l['coeff']} ({l['conf']:.1f}%)" for l in b['legs']])
            lines.append(f"🔥 Экспресс Панамачи #{i}\n{legs}\nИтоговый кэф: {b['combo_coeff']} | Уверенность: {b['confidence']}%\nОкно: {b['entry_window']}\n")
        await q.edit_message_text('\n'.join(lines)[:4000])
