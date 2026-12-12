import os
from dotenv import load_dotenv
from telegram.ext import Application,CommandHandler
from dataclasses import dataclass
import DataBase.sqlite as sql

import AsyncFunctions as Af

load_dotenv()
TOKEN=os.getenv('TOKEN_BOT_TELEGRAM')

def main():
    app=Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler('start',Af.start))
    app.add_handler(CommandHandler('gasto',Af.gasto))
    app.add_handler(CommandHandler('resumen',Af.resumen))
    app.add_handler(CommandHandler('borrar',Af.borrar))
    
    app.run_polling()

@dataclass
class Gasto:
    Importe:int=0
    Tipo:str='vacio'
    Entidad:str='vacio'
    
    def SaveData(self):
        sql.RegistrarGasto(self.Importe,self.Tipo,self.Entidad)

def Parametros(var):
    string=var[7:]
    VarList=string.split(',')
    importe=VarList[0].strip().lower()
    tipo=[VarList[1].strip().lower()]
    entidad=VarList[2].strip().lower()
    FinalList=[importe,tipo,entidad]
    gasto=Gasto(*FinalList)
    gasto.SaveData()
    return FinalList

def DatRes():
    gasto=[]
    resumen=sql.Resumen()
    for lista in resumen:
        importe=str(lista[0])
        fecha=lista[1]
        tipo=lista[2]
        entidad=lista[3]
        IdGasto=lista[4]
        try:
            eur=importe[:-2]
            cent=importe[-2:]
            din=f'{eur}.{cent}'
            gasto.append([din,tipo,entidad,fecha,IdGasto])
        except Exception as e:
            print('DatRes error:',e,type(e).__name__)
    return gasto

def InfoRes():
    resumen=DatRes()
    text=''
    for lista in resumen:
        importe=lista[0]
        tipo=lista[1]
        entidad=lista[2]
        fecha=lista[3]
        IdGasto=lista[4]
        cadena=f"""Id: {IdGasto} \nImporte: {importe} \nTipo: {tipo} \nEntidad: {entidad} \nFecha: {fecha}\n-------------------------------------------\n"""
        text+=cadena
    return text

if __name__ == '__main__':
    main()