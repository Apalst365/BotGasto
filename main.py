import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application,CommandHandler,MessageHandler,ContextTypes,filters

load_dotenv()
TOKEN=os.getenv('TOKEN_BOT_TELEGRAM')

async def start (update:Update,contex:ContextTypes.DEFAULT_TYPE):
    #await update.message.reply_text('Soy Gaspi, tu bot de gestion de gastos')
    instrucciones='Hola soy Gaspi, tu bot de gestion de datos\n Los comandos que puede usar son:\n /start, /help. Sirven para ver los comandos que puedes utilizar\n /gasto. Sirve para añadir un gasto que hayas hecho (importe,tipo,entidad)\n Los tipos de gasto son:\n - Capricho\n - Necesidad\n - Gasto fijo\n Puedes agregar tus propios tipos poniendo uno de los que no se hayan mencionado'
    await update.message.reply_text(instrucciones)

async def gasto (update:Update,contex:ContextTipes.DEFAULT_TYPE):
    text=update.to_dict()["message"]
    text=text["text"]
    await update.message.reply_text(text)
    
def main():
    app=Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler('start',start))
    app.add_handler(CommandHandler('gasto',gasto))

    app.run_polling()

if __name__ == '__main__':
    main()