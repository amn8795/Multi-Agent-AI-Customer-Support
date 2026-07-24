from datetime import datetime

from agents.billing_agent import billing_agent
from agents.technical_agent import technical_agent
from agents.faq_agent import faq_agent
from services.gemini import ask_gemini

from memory.chat_memory import add_message, get_history
from database.chat_db import save_chat


def route_message(message):
    msg = message.lower().strip()

    # -------------------------
    # Current Date
    # -------------------------
    date_keywords = [
        "today",
        "today date",
        "date",
        "current date",
        "what is today's date",
        "what is the date today",
        "today's date",
        "aaj",
        "aaj ki date",
        "aaj ka date",
        "aaj ka kya date hai",
        "aaj ki tarikh",
        "today date"
    ]

    if any(keyword in msg for keyword in date_keywords):
        reply = datetime.now().strftime(
            "📅 Today's date is %d %B %Y."
        )

        save_chat(message, reply)
        return reply

    # -------------------------
    # Current Time
    # -------------------------
    time_keywords = [
        "time",
        "current time",
        "what time is it",
        "time now",
        "samay",
        "abhi kitna baje hai",
        "time kya hua hai",
        "current time please"
    ]

    if any(keyword in msg for keyword in time_keywords):
        reply = datetime.now().strftime(
            "🕒 Current time is %I:%M %p."
        )

        save_chat(message, reply)
        return reply

    # -------------------------
    # Keywords
    # -------------------------

    billing_keywords = [
        "payment",
        "refund",
        "invoice",
        "subscription",
        "billing",
        "price"
    ]

    technical_keywords = [
        "login",
        "password",
        "bug",
        "error",
        "issue",
        "technical"
    ]

    faq_keywords = [
        "hours",
        "timing",
        "contact",
        "company"
    ]

    # -------------------------
    # Billing Agent
    # -------------------------
    if any(word in msg for word in billing_keywords):
        reply = billing_agent(message)
        save_chat(message, reply)
        return reply

    # -------------------------
    # Technical Agent
    # -------------------------
    elif any(word in msg for word in technical_keywords):
        reply = technical_agent(message)
        save_chat(message, reply)
        return reply

    # -------------------------
    # FAQ Agent
    # -------------------------
    elif any(word in msg for word in faq_keywords):
        reply = faq_agent(message)
        save_chat(message, reply)
        return reply

    # -------------------------
    # Gemini AI
    # -------------------------
    else:
        history = get_history()

        reply = ask_gemini(message, history)

        add_message("User", message)
        add_message("Assistant", reply)

        save_chat(message, reply)

        return reply