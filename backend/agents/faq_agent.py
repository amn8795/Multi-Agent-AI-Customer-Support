def faq_agent(message):

    msg = message.lower()

    if "hours" in msg or "timing" in msg:
        return "🕘 Our support is available from 9:00 AM to 6:00 PM."

    elif "contact" in msg or "phone" in msg:
        return "📞 Contact us at +91-9876543210 or support@company.com"

    elif "price" in msg or "pricing" in msg:
        return "💰 Our plans start from ₹499/month."

    elif "company" in msg:
        return "🏢 We are a Multi-Agent AI Customer Support company."

    else:
        return "❓ Sorry, I couldn't find an answer. Please ask another question."