#!/usr/bin/env python3
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from app.services.agent import analyze_and_decide, execute_action
from app.db import get_latest_readings, get_devices, get_alerts

BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "IoT Agent Bot Active\n\n"
        "Commands:\n"
        "/status - System status\n"
        "/devices - List devices\n"
        "/alerts - Recent alerts\n"
        "/data - Latest readings"
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    devices = get_devices()
    readings = get_latest_readings(limit=5)
    msg = f"System Online\nDevices: {len(devices)}\nReadings: {len(readings)}"
    await update.message.reply_text(msg)

async def devices(update: Update, context: ContextTypes.DEFAULT_TYPE):
    devs = get_devices()
    msg = "Devices:\n" + "\n".join([d['device_id'] for d in devs]) if devs else "No devices"
    await update.message.reply_text(msg)

async def alerts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    alts = get_alerts(limit=5)
    msg = "Alerts:\n" + "\n".join([f"{a['alert_type']}: {a['message']}" for a in alts]) if alts else "No alerts"
    await update.message.reply_text(msg)

async def data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    readings = get_latest_readings(limit=3)
    msg = "\n".join([f"{r['device_id']}: {r['temperature']}°C, {r['humidity']}%" for r in readings]) if readings else "No data"
    await update.message.reply_text(msg)

def run_telegram_bot():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("devices", devices))
    app.add_handler(CommandHandler("alerts", alerts))
    app.add_handler(CommandHandler("data", data))
    print("Telegram bot started")
    app.run_polling()
