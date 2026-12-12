from telegram import Update
from telegram.ext import MessageHandler,ContextTypes,filters

import main as m

async def start (update:Update,contex:ContextTypes.DEFAULT_TYPE):
    
    instrucciones='''Hola soy Gaspi, tu bot de gestion de gastos\n
    Los comandos que puede usar son:\n
    /start, /help. Sirven para ver los comandos que puedes utilizar\n
    /gasto. Sirve para añadir un gasto que hayas hecho (importe,tipo,entidad)\n
    Los tipos de gasto son:\n
    - Capricho\n 
    - Necesidad\n 
    - Gasto fijo\n
    Puedes agregar tus propios tipos poniendo uno de los que no se hayan mencionado\n
    /resumen. Con esto se te mostraran todos los gastos que gaurdados'''

    await update.message.reply_text(instrucciones)

async def gasto (update:Update,contex:ContextTypes.DEFAULT_TYPE):
    message=update.to_dict()["message"]
    text=str(message["text"])
    lista=m.Parametros(text)
    await update.message.reply_text(lista)

async def resumen(update:Update,contex:ContextTypes.DEFAULT_TYPE):
    text=m.InfoRes()
    await update.message.reply_text(text)

async def borrar(update:Update,contex:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('En Produccion')