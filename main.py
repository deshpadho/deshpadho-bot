from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "यहाँ अपना Token डालो"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🙏 नमस्ते! DeshPadho Bot में आपका स्वागत है!\n\n"
        "कौन सी Class या Exam की तैयारी करना है?\n\n"
        "🏫 School Classes:\n"
        "1️⃣ Class 8\n"
        "2️⃣ Class 9\n"
        "3️⃣ Class 10 Board\n"
        "4️⃣ Class 11\n"
        "5️⃣ Class 12 Board\n\n"
        "🎯 Competitive Exams:\n"
        "6️⃣ SSC\n"
        "7️⃣ Railway\n"
        "8️⃣ NEET\n"
        "9️⃣ JEE\n"
        "🔟 Police/Patwari\n\n"
        "नंबर लिखो और भेजो! 📚"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text == "1":
        context.user_data["last_q"] = "1"
        await update.message.reply_text("✅ Class 8 चुना!\n\n📝 Question:\nभारत कब आजाद हुआ?\n\nA) 1942\nB) 1950\nC) 1947\nD) 1945\n\nजवाब दो: A, B, C या D")
    elif text == "2":
        context.user_data["last_q"] = "2"
        await update.message.reply_text("✅ Class 9 चुना!\n\n📝 Question:\nबल का SI मात्रक क्या है?\n\nA) जूल\nB) वाट\nC) न्यूटन\nD) पास्कल\n\nजवाब दो: A, B, C या D")
    elif text == "3":
        context.user_data["last_q"] = "3"
        await update.message.reply_text("✅ Class 10 चुना!\n\n📝 Question:\nपानी का सूत्र?\n\nA) CO2\nB) H2O\nC) NaCl\nD) O2\n\nजवाब दो: A, B, C या D")
    elif text == "4":
        context.user_data["last_q"] = "4"
        await update.message.reply_text("✅ Class 11 चुना!\n\n📝 Question:\nप्रकाश की गति?\n\nA) 3×10⁸ m/s\nB) 3×10⁶ m/s\nC) 3×10¹⁰ m/s\nD) 3×10⁴ m/s\n\nजवाब दो: A, B, C या D")
    elif text == "5":
        context.user_data["last_q"] = "5"
        await update.message.reply_text("✅ Class 12 चुना!\n\n📝 Question:\nDNA का पूरा नाम?\n\nA) Deoxyribonucleic Acid\nB) Diribonucleic Acid\nC) Deoxyribose Acid\nD) Double Nucleic Acid\n\nजवाब दो: A, B, C या D")
    elif text == "6":
        context.user_data["last_q"] = "6"
        await update.message.reply_text("✅ SSC चुना!\n\n📝 Question:\nभारत का सबसे बड़ा राज्य?\n\nA) उत्तर प्रदेश\nB) मध्य प्रदेश\nC) राजस्थान\nD) महाराष्ट्र\n\nजवाब दो: A, B, C या D")
    elif text == "7":
        context.user_data["last_q"] = "7"
        await update.message.reply_text("✅ Railway चुना!\n\n📝 Question:\nभारतीय रेलवे की स्थापना?\n\nA) 1853\nB) 1947\nC) 1869\nD) 1900\n\nजवाब दो: A, B, C या D")
    elif text == "8":
        context.user_data["last_q"] = "8"
        await update.message.reply_text("✅ NEET चुना!\n\n📝 Question:\nमानव शरीर में हड्डियां?\n\nA) 200\nB) 206\nC) 212\nD) 196\n\nजवाब दो: A, B, C या D")
    elif text == "9":
        context.user_data["last_q"] = "9"
        await update.message.reply_text("✅ JEE चुना!\n\n📝 Question:\nNewton का पहला नियम?\n\nA) बल=द्रव्यमान×त्वरण\nB) जड़त्व का नियम\nC) क्रिया-प्रतिक्रिया\nD) ऊर्जा संरक्षण\n\nजवाब दो: A, B, C या D")
    elif text == "10":
        context.user_data["last_q"] = "10"
        await update.message.reply_text("✅ Police चुना!\n\n📝 Question:\nभारत के प्रथम PM?\n\nA) सरदार पटेल\nB) महात्मा गांधी\nC) जवाहरलाल नेहरू\nD) डॉ. अंबेडकर\n\nजवाब दो: A, B, C या D")
    elif text.upper() in ["A","B","C","D"]:
        answers = {
            "1": ("C", "भारत 15 अगस्त 1947 को आजाद हुआ"),
            "2": ("C", "बल का SI मात्रक न्यूटन है"),
            "3": ("B", "पानी का सूत्र H2O है"),
            "4": ("A", "प्रकाश की गति 3×10⁸ m/s है"),
            "5": ("A", "DNA = Deoxyribonucleic Acid"),
            "6": ("C", "राजस्थान भारत का सबसे बड़ा राज्य है"),
            "7": ("A", "भारतीय रेलवे 1853 में शुरू हुई"),
            "8": ("B", "मानव शरीर में 206 हड्डियां हैं"),
            "9": ("B", "Newton का पहला नियम जड़त्व का नियम है"),
            "10": ("C", "जवाहरलाल नेहरू प्रथम PM थे"),
        }
        last = context.user_data.get("last_q", "6")
        correct, explanation = answers.get(last, ("C", "सही जवाब C है"))
        if text.upper() == correct:
            await update.message.reply_text(f"✅ शाबाश! बिल्कुल सही! 🎉\n\n📝 {explanation}\n\nअगला Question: /start दबाओ 🚀")
        else:
            await update.message.reply_text(f"❌ गलत!\n\n✅ सही जवाब: {correct}\n📝 {explanation}\n\nदोबारा try करो! /start दबाओ 💪")
    else:
        await update.message.reply_text("1️⃣ Class 8\n2️⃣ Class 9\n3️⃣ Class 10\n4️⃣ Class 11\n5️⃣ Class 12\n6️⃣ SSC\n7️⃣ Railway\n8️⃣ NEET\n9️⃣ JEE\n🔟 Police\n\nसही नंबर भेजो!")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()
