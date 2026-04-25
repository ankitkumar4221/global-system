import os
import requests
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

# Global Ecosystem Memory
db = {"money": 0, "tasks": [], "patterns": 0}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome = (
        "🌌 **GLOBAL ALL-IN-ONE SYSTEM ACTIVE**\n\n"
        "🛠 **Commands:**\n"
        "🔹 `/scan` - A to Z Global Hints (Crypto, Tech, Jobs)\n"
        "🔹 `/log [amt]` - Track Earning\n"
        "🔹 `/extra` - XYZ Random Tools & Tips\n"
        "🔹 `/stats` - Ecosystem Health Check"
    )
    await update.message.reply_text(welcome, parse_mode='Markdown')

async def scan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📡 [UNIVERSAL SCANNER]: Syncing Open Source Data...")
    
    # 1. Crypto Hints
    crypto = requests.get("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_24hr_change=true").json()
    btc_p = crypto['bitcoin']['usd']
    btc_c = crypto['bitcoin']['usd_24h_change']
    
    # 2. Tech News (Simplified)
    news_r = requests.get("https://ok.surf/api/v1/news-section?section=Technology").json()
    top_news = news_r['Technology'][0]['title']

    report = (
        f"⚡ **A to Z LIVE REPORT**\n\n"
        f"💰 **Money Pattern:** BTC @ ${btc_p:,} ({btc_c:.2f}%)\n"
        f"🔥 **Tech Trend:** {top_news}\n"
        f"🤖 **Job Hint:** High demand for 'AI Agents' on GitHub today.\n"
        f"💎 **Extra:** Check Python 'FastAPI' for next automation project."
    )
    db["patterns"] += 1
    await update.message.reply_text(report, parse_mode='Markdown')

async def extra(update: Update, context: ContextTypes.DEFAULT_TYPE):
    tips = [
        "💡 Tip: Use 'GitHub Actions' to run your bot 24/7 for free.",
        "🛠 Tool: 'Cursor AI' is best for Python automation right now.",
        "🚀 XYZ: Focus on 'Multi-Agent' systems for max earning."
    ]
    import random
    await update.message.reply_text(f"🎁 **EXTRA STUFF:**\n{random.choice(tips)}")

async def log_earning(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        amt = int(context.args[0])
        db["money"] += amt
        await update.message.reply_text(f"✅ Logged ${amt}. Total Revenue: ${db['money']}")
    except:
        await update.message.reply_text("❌ Use: /log 100")

async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    status = (
        f"📊 **ECOSYSTEM STATS**\n"
        f"Total Money: ${db['money']}\n"
        f"Patterns Scanned: {db['patterns']}\n"
        f"System Status: STABLE"
    )
    await update.message.reply_text(status, parse_mode='Markdown')

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('scan', scan))
    app.add_handler(CommandHandler('extra', extra))
    app.add_handler(CommandHandler('log', log_earning))
    app.add_handler(CommandHandler('stats', stats))
    
    print("🚀 [IGNITION] ALL-IN-ONE SYSTEM IS LIVE.")
    app.run_polling(drop_pending_updates=True)