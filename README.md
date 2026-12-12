# Bot gastos
Es un bot de telegram que se encargara de leer mis gastos personales y me permitira organizarme

## Primera version
'/gasto <importe> <tipo> <entidad>' guarda el gasto.
'/resumen' muestra los gastos totales del mes ordenados por categorias.
'/borrar' elimina el gasto que tu quiera en funcion al id

## Ideas futuras
- Eliminar gasto
- Filtros para el resumen (/resumen mes, /resumen <tipo>, etc)
- Confirmacion de gasto
- Vincular con la app del banco
- Ingresos
- Saldo
- Multiusuario
- Exportar a excel
- Graficas
- Avisos por exceso de gasto
- Calculos a largo plazo
- Planificacion automatica de gasto
- Recortes de presupuesto
- Interconexion con mas bots para hacer un asistente completo
- Guardado automatico de gastos


## COMANDOS
- /gasto. Despues de poner este comando deberemos de poner <importe>,<tipo>,<entidad>. Esto lo que hace es guardar el gasto que se haya producido.
Internamente lo que se hara sera cojer el importe y guardarlo en la tabla gastos con la fecha del gasto para identificarlo se le asignara un id con un autoincrement, luego el tipo si no esta registrado se guardara en la tabla tipos y se asignara al gasto en la relacion, y lo mismo con entidad
- /resumen. En resumen mostrara los gastos generados el ultimo mes

## FUNCIONAMIENTO INTERNO
El bot recibira 3 valores diferentes:
- **Importe**. Que es el dinero gastado en la transacción.
- **Tipo**. Esto es creencia personal a nivel orientativo ya que existiran tipos predefinidos (Caprichos,Necesidad,GastoFijo), puede que un futuro haya mas tipos.
- **Entidad**. Es quien recibe la transacción, por ejemplo, si compras algo en el mercadona la <entidad> seria Mercado, este dato resistira espacios, para evitar duplicados el programa lo pasara el texto de entidad al mayusculas y sin espacios asi si se escribe dos veces la misma entidad de diferente manera se guardara usando la que se escribio la primera vez.

## FUCIONAMIENTO DEL SERVIDOR
La raspberry que use para ejecutar el programa de forma constante abrira la conexion con la API y la matendra abierta por un tiempo predeterminado definido con un (timeout=<segundos>) cuando pase el tiempo la conexion se cierra y se vuelve abrir si asi lo programo.

## SISTEMA DE BACKUPS
Como los componenetes que voy a usar como almacenamiento de la raspberry tienen ya bastantes años pese al hecho de que siguen funcionando no me fio de que no vayan a fallar por lo que tengo pensando una configuración de backups:
**1.- Local**
En un primer momento la raspberry guardara la base de datos en un usb de 8gb asi separo el sistema de los datos evitandome que si falla uno de los dos no perderlo todo.
**2.- Ordenador**
Como la base de datos no va a ocupar casi nada usare mi disco duro secundario de 250gb para que al encender mi ordenador este haga una copia de seguridad registrado tanto el dia como la hora.
**3.- Disco Duro Externo**
En el momento que mi ordenador detecte mi disco duro Externo guardara en este las copias de seguridad que no tenga, esto para mi no resulta una molestia porque el disco duro cuenta con 1tb de almacenamieto.

Con esto lo que consigo es que pase lo que pase tenga siempre una copia de seguridad una en local otra en mi ordenador personal y otra en un disco duro externo.


### Planificacion
**HomeLab**. Voy a necesitar un servidor ya sea una raspberry o un mini pc en un futuro tirare por lo bajo e ire a por la raspberry Zero 2 W, luego ya cuando quiera meter el NAS me planteare lo del MiniPc.
*Precio*
- Raspberry Zero 2 W(512Mb RAM): 35 Euros (no tiene puerto Ethernet)
- Raspberry Pi 3 B+: 50/60 Euros (Puerto ethernet|4 USB)
- Raspberry Pi 4 (4GB Ram): 80 Euros (Sin carcasa ni cable)

*Decision Final*
Al final como la Raspberry Zero 2 W no cuenta con un puerto Ethernet no me sirve para tener estabilidad de red por lo que como ya tengo experiencias con proyectos de python usando una Raspberry Pi 3 B buscare su modelo Plus o cualquiera similar que cuente con el puerto Ethernet ya que así la comunicacion es mas estable.

**Switch**. Para no tener que tirar otro cable de red de unos 15m me renta mas comprar un switch para conectar la raspberry a la red.
*Precio*. 
- Conmutador TP-Link LS1005G 5 puertos Gigabit no gestionado: 11.99 Euros

**Disco Duro**. Como las tarjetas sd tienen poco almacenamiento y durabilidad decidi tirar por un disco duro externo sacrificando algo de velocidad ya que no se necesita una gran velocidad de respuesta (esto no significa que vaya a ser lento)

#### Precio Estimado
***80 Euros***

### SO de la Raspberry
Usare el SO Raspberry Pi OS Lite ya que consume un maximo de 70MB de RAM en reposo aunque existe la opcion de DietPi que consume un maximo de 40MB de RAM en reposo, prefiero usar la version de Raspberry ya que en caso de error puedo encontrar mas documentación sobre este sistema ya sea en foros o en Stack Overflow

### OBSTACULOS
#### 1.- Alojamiento
**Sintoma**. El principal problema es que el programa debe de estar siempre en ejecucion por lo que necesito algo que haga de servidor sin que consuma demasiada luz, esto hace que mi ordenador personal quede fuera del abanico de las opciones.

**Posibles Soluciones**
Esto me daja dos soluciones posibles:
1.- Comprar una Raspberry.
2.- Buscar algun Host obline con la opcion gratuita ya que no quiero estar ligado a ninguna subscriopcion mas.

**Fecha**
02-12-2026

