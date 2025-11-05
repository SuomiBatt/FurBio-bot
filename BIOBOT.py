from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import os

# === CONFIGURA TU TOKEN AQUÍ ===
TOKEN = "8560342815:AAHODVEi5qqzE0T8cevr6DLtiEtfwx6QSVQ"

# === LISTA NEGRA (editable por admins) ===
blacklist = set(["palabrota1", "palabrota2"])

# === Comando /start ===
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "HOLA!. Soy BIO la Protogen.\n"
        "Y estoy aqui para ¡ELIMINAR PALABRAS MALAS!."
        "aqui mis comandos:\n"
        "/addblacklist <palabra> = añade una palabra funable\n"
        "/removeblacklist <palabra> = saca una palabra... ¿por qué?\n"

    )

# === Comando /addblacklist (solo admins) ===
async def add_blacklist(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat = update.effective_chat

    # Verificar si el usuario es admin
    member = await chat.get_member(user.id)
    if member.status not in ["administrator", "creator"]:
        await update.message.reply_text("NAH.")
        return

    if not context.args:
        await update.message.reply_text("Uso: /addblacklist palabra1 palabra2 ...")
        return

    new_words = [word.lower() for word in context.args]
    blacklist.update(new_words)
    await update.message.reply_text(f"✅ Palabras añadidas a la lista negra: {', '.join(new_words)}")

# === Comando /removeblacklist (solo admins) ===
async def remove_blacklist(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat = update.effective_chat

    member = await chat.get_member(user.id)
    if member.status not in ["administrator", "creator"]:
        await update.message.reply_text("MMM NAO NAO.")
        return

    if not context.args:
        await update.message.reply_text("Uso: /removeblacklist palabra1 palabra2 ...")
        return

    removed = [word.lower() for word in context.args if word.lower() in blacklist]
    for word in removed:
        blacklist.discard(word)

    if removed:
        await update.message.reply_text(f"Palabras eliminadas de la lista negra: {', '.join(removed)}")
    else:
        await update.message.reply_text("Ninguna palabra coincidió con la lista negra.")

# === Comando /showblacklist (solo admins) ===
async def show_blacklist(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat = update.effective_chat

    member = await chat.get_member(user.id)
    if member.status not in ["administrator", "creator"]:
        await update.message.reply_text("NU UH :3.")
        return

    if blacklist:
        await update.message.reply_text("Lista negra actual:\n" + ", ".join(blacklist))
    else:
        await update.message.reply_text("La lista negra está vacía.")

# === Manejador de mensajes ===
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    text = update.message.text.lower()
    user = update.effective_user
    chat = update.effective_chat

    # Respuesta al comando "pet"
    if text.strip() == "pet":
        await update.message.reply_text("MEOW :3")
        return

    # Revisión de lista negra
    for bad_word in blacklist:
        if bad_word in text:
            try:
                await update.message.delete()
                await chat.send_message(
                    f"OIE! {user.mention_html()} NO DIGAS ESO ACA! >:/.",
                    parse_mode="HTML"
                )
            except Exception as e:
                print(f"Error eliminando mensaje: {e}")
            break

# === MAIN ===
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("addblacklist", add_blacklist))
    app.add_handler(CommandHandler("removeblacklist", remove_blacklist))
    app.add_handler(CommandHandler("showblacklist", show_blacklist))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🐾 Bot encendido y vigilando...")
    app.run_polling(allowed_updates=["message", "edited_message"])

if __name__ == "__main__":
    main()
