import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application,CommandHandler,MessageHandler,ContextTypes,filters
from dataclasses import dataclass

load_dotenv()
TOKEN=os.getenv('TOKEN_BOT_TELEGRAM')

@dataclass
class Ingreso:
    Importe:int=0
    Tipo:str='vacio'
    Entidad:str='vacio'
    
    #def SaveData():
    #    print('en proceso')

async def start (update:Update,contex:ContextTypes.DEFAULT_TYPE):
    #await update.message.reply_text('Soy Gaspi, tu bot de gestion de gastos')
    instrucciones='''Hola soy Gaspi, tu bot de gestion de datos\n 
    Los comandos que puede usar son:\n 
    /start, /help. Sirven para ver los comandos que puedes utilizar\n 
    /gasto. Sirve para añadir un gasto que hayas hecho (importe,tipo,entidad)\n 
    Los tipos de gasto son:\n 
    - Capricho\n 
    - Necesidad\n 
    - Gasto fijo\n 
    Puedes agregar tus propios tipos poniendo uno de los que no se hayan mencionado'''

    await update.message.reply_text(instrucciones)

async def gasto (update:Update,contex:ContextTipes.DEFAULT_TYPE):
    message=update.to_dict()["message"]
    text=str(message["text"])
    info=Parametros(text)
    await update.message.reply_text(info)
    
def main():
    app=Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler('start',start))
    app.add_handler(CommandHandler('gasto',gasto))

    app.run_polling()

def Parametros(var):
    string=var[7:]
    VarList=string.split(',')
    car1=VarList[0].strip()
    car2=VarList[1].strip()
    car3=VarList[2].strip()
    FinalList=[car1,car2,car3]
    return FinalList

if __name__ == '__main__':
    main()