Analisis y Diseño | Consultas: 

	

Dentro de un registro nuevo, cuales serían los campos para completar la información

Se selecciona el tipo de plantilla que se va a desplegar (Previamente cargada). La plantilla se refiere al árbol documentario creado. 

Deberá a ver 3 tipos de árboles documentarios “Re venta”, “Servicio” y “Proyecto”

Se selecciona el tipo, aquí se debe seleccionar si es “Servicio” , “Proyecto” o “Reventa” 

Nombre del servicio o proyecto – Este debe ser un campo de texto y numero de 30 caracteres aproximadamente 

Descripción del Servicio o proyecto – Este debe ser un campo de texto y numero de 90 caracteres aproximadamente

Nro de OPP – Este debe ser un campo de texto y numero de 20 caracteres aproximadamente

Nro de Orden de compra – Este debe ser un campo de texto y numero de 20 caracteres aproximadamente

Monto – Numérico 

Moneda – Debe ser campo de lista “USD” “PEN” “EURO”

Service category – Debe ser campo de lista con los siguientes campos 

S01 - Service Agreements

S02 - Installation and Commissioning

S07 – Training

S11 - Spares and Consumables

S19 – Maintenance

S26 - Technical Support and Repairs

S33 - Engineering and Consulting

S40 - Advanced Services

S52 - Extensions, Upgrades and Retrofits

S57 - End of Life Services

S61 - Replacement



Cliente – Debe ser campo de lista de clientes (La lista de cliente esta adjunta)

Este campo debe poder ser actualizado por Administrador total y Gestor

Dueño de la orden – Debe ser un campo de lista de personas 

La persona que se agregue en este campo deberá recibir la notificación cuando se crea y cierra el Servicio o proyecto

Customer Support: – Debe ser un campo de lista de personas

Customer (Persona que se agregue en este campo será el primer aprobador ) 

Controller: – Debe ser un campo de lista de personas

Controller (Persona que se agregue en este campo será el segundo aprobador )

Ingreso de Usuarios: Debe ser un campo de lista de personas

Las Personas que se agregue en este campo recibirán la notificación cuando se crea y cierra el servicio y proyecto.

Los usuarios que se agreguen en esta lista tendrán acceso para adjuntar documentos (Se adjunta lista de usuarios con permisos para agregar y editar documentos)        

Documentos de registro de orden: Aquí el sales specialist/ sales Support deberá almacenar la siguiente documentación comercial 

Propuesta técnica y  Comercial – (Campo obligatorio) 

Orden de compra del cliente - Contrato – (Campo obligatorio)

Full Cost Model – (Campo obligatorio)

Check list de registro de OC – (Campo obligatorio)

Orden de venta – (Campo no es obligatorio)

Otros – (Campo no es obligatorio)





Botón “Submit”: Registrar e iniciar el flujo de aprobación.  Estado “En Revisión”

Este botón solicitará al primer aprobador la creación del site del servicio. Y enviará notificación 

NOTIFICACIÓN AL CUSTOMER 

Estimado(a) Aprobador, 
Se ha solicitado la aprobación del registro de la orden relacionada al “Nro de OPP”  y  “Nro de Orden de compra”.  La aprobación generará la creación del site documentario del servicio / proyecto: “Nombre del servicio o proyecto” , 
Para visualizar el registro dar click aquí. 
Atentamente, 



Para la aprobación, la herramienta debe mostrar un campo para que el Customer pueda adjuntar la Orden de venta (Campo no es obligatorio)



Una vez aprobado deberá llegar la notificación al Controller 

NOTIFICACIÓN AL CONTROLLER



Estimado(a) Aprobador, 
Se ha solicitado la aprobación del registro de la orden relacionada al “Nro de OPP”  y  “Nro de Orden de compra”.  La aprobación generará la creación del site documentario del servicio / proyecto: “Nombre del servicio o proyecto” , 
Para visualizar el registro dar click aquí. 
Atentamente, 





Una vez aprobado el registro, se debe generar en automático el site/árbol documentario, el estado de este será “En Proceso” y debe llegar una notificación a todos los usuarios que se han registrado en los puntos K) , l) y m) 

 

NOTIFICACIÓN DE REGISTRO DE ORDEN 

Estimado(a) usuario, 
Se ha registrado el servicio “Nombre del servicio o proyecto” con numero de OPP “Nro de OPP”. 
Para visualizar el registro dar click aquí. 
Atentamente, 



Botón “Draft”: Estado “En Borrador”

Los campos mínimos requeridos para generar un registro en DRAFT son; 

Nombre del servicio o proyecto – Este debe ser un campo de texto y numero de 30 caracteres aproximadamente 

Descripción del Servicio o proyecto – Este debe ser un campo de texto y numero de 90 caracteres aproximadamente

Nro de OPP – Este debe ser un campo de texto y numero de 20 caracteres aproximadamente

Nro de Orden de compra – Este debe ser un campo de texto y numero de 20 caracteres aproximadamente



Solo se debe notificar a la persona que registro que tiene un registro pendiente.



NOTIFICACIÓN DE REGISTRO DE ORDEN | Draft

Estimado(a) usuario, 
Se ha registrado el servicio “Nombre del servicio o proyecto” con numero de OPP “Nro de OPP” en borrador.


Para visualizar el registro dar click aquí. 
Atentamente, 



NOTIFICACION RECORDATORIO – REGISTRO DE ORDEN | En Draft (Una vez a la semana – Lunes a 9am)



Estimado(a) usuario, 
Para recordarle que el servicio “Nombre del servicio o proyecto” con numero de OPP “Nro de OPP” aún no ha iniciado el flujo de aprobación.


Para visualizar el registro y enviarlo dar click aquí. 
Atentamente, 





**IMPORTANTE:

*Si un registro se encuentra en estado “En borrador”, el usuario que registró, el administrador total y Gestor, pueden cancelar el registro y el estado quedaría en “Cancelado”. La herramienta debe solicitar que se indique el motivo del rechazo. Botón: “Cancelar Registro” 



La herramienta debe permitir visualizar estos registros cancelados.



*Cuando un registro ya fue aprobado y se generó el árbol documentario (estado “En proceso), el Customer support, administrador total y gestor deberán tener la opción de Cancelar el proyecto/servicio siempre y cuando sea necesario. El estado cambiaría a “Servicio/Proyecto Cancelado”







¿Solo el Sales specialist puede ingresar un nuevo registro? o también podría el administrador total?

Los que inician el registro son el Sales Specialist y el Sales Support 

También debería poder ingresar el registro el Administrador Total y Gestor

Ver lista de usuarios 





Dentro de la lista de registros, nos validan la visualización de cada rol:



Customer support: Solo podría visualizar los registros que se encuentran en estado "revisión" o puede visualizar todos los registros de cualquier estado. 

Customer support los registros puede ver en cualquier estado 



Sales specialist-Sales Support: Solo puede ver sus registros en cualquier estado

Sales specialist-Sales Support puede ver en cualquier estado 



Administrador total: Puede visualizar todos los registros de cualquier estado

Si

Controller: solo puede visualizar los registros que se encuentran en estado "En proceso"?

Si, debe visualizar los que están en estado “En revisión”, “En proceso”

Gestor de Portal: Interactúa con la lista de registros? Si correcto, registros en que estado?

Si, con todos. Y debe tener acceso a los mantenedores de Clientes y Aprobadores. 

Cuál es el proceso para cerrar el registro y quien lo realiza? 

*Cuando el registro se encuentre en estado “En proceso”, la herramienta debe mostrar un botón para cerrar el servicio/Proyecto (btn “Cerrar”).



El botón solo debe ser visualizado por el Customer Support y Usuario (los que fueron definidos para cargar los documentos). 



La herramienta antes de cerrar el proyecto/servicio, debe indicar al usuario si esta seguro de la acción. 



La herramienta debe enviar una notificación a todas las personas involucradas. Sales Specialist-Sales Support, Customer Support, Controller, todos los usuarios registrados para cargar documento. 



NOTIFICACIÓN DE CIERRE DE PROYECTO/SERVICIO

Estimado(a) usuario, 
Se ha cerrado el servicio “Nombre del servicio o proyecto” con numero de OPP “Nro de OPP”.


Para visualizar el registro dar click aquí. 
Atentamente, 



Servicio à esto debería mostrarse tal como se registro. 



¿Quién y que campos se puede modificar después de un cierre?

No se debe poder modificar ningún campo después del cierre. Solo se puede modificar el árbol documentario. 



Adicionalmente, se comparte la descripción de los Roles y Estados: 

Roles:

Sales Specialist-Sales Support --> Registra servicios/proyectos, Editar (Activity Log - Bitácora) 

Customer Support --> 1er nivel Aprueba/Rechaza registro inicial

Controller --> 2do nivel Aprueba/Rechaza 

Gestor --> encargado de cargar/modificar el árbol

Usuario --> cargará los documentos en el repositorio para cada servicio/proyecto al que ha sido asignado (Arbol)

Administrador total  à Persona que tendrá acceso total a la herramienta. Podrá Crear/editar registros y tendrá acceso al módulo de mantenimiento. (De preferencia Personal IS, para soporte exclusivo mediante tickets a través de MyIS)



Estado: 

En borrador

En revisión à Estado en el que permanece el registro durante las aprobaciones

Aprobado à Cuando el Customer aprobó

En proceso à Cuando ya fue aprobado por el controller

En observacion à Cuando el Customer o controller rechazan el registro. Y se debe devolver al Sales Specialist-Sales Support para la revisión. 

Cancelado à que es cuando se cancela un registro en Draft

Servicio/Proyecto Cancelado à Es cuando ya se registro el proyecto/servicio y se generó el árbol documentario, pero el servicio/proyecto fue cancelado. Esto solo puede hacerlo el Customer Support.

Cerrado
