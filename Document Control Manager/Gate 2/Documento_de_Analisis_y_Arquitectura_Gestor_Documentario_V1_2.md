**[Imagen 1]** Descripción de imagen: recurso incrustado | tamaño aprox: 793x446px.

–    	

**[Imagen 2]** Descripción de imagen: recurso incrustado.

**[Imagen 3]** Descripción de imagen: recurso incrustado.

**[Imagen 4]** Descripción de imagen: recurso incrustado | tamaño aprox: 632x292px.

**[Imagen 5]** Descripción de imagen: recurso incrustado | tamaño aprox: 793x188px.

**[Imagen 6]** Descripción de imagen: recurso incrustado | tamaño aprox: 204x793px.

REVISIONES

Registro de cambios





<!-- Tabla 1 convertida a formato Markdown. -->

| Fecha | Autor | Versión | Referencia de cambios |

| --- | --- | --- | --- |

| 22/08/2024 | Alexander Eldifonso | 1.0 | Creación de documento |

| 28/08/2024 | Alexander Paisig | 1.1 | Actualización de documento |

| 04/09/2024 | Alexander Paisig | 1.2 | Actualización de extensión |





Revisores





<!-- Tabla 2 convertida a formato Markdown. -->

| Nombre | Versión | Posición | Fecha |

| --- | --- | --- | --- |

| Lady Chuquizuta | 1.0 | Jefe de proyecto | 23/08/2024 |

| Lady Chuquizuta | 1.1 | Jefe de proyecto | 28/08/2024 |

| Lady Chuquizuta | 1.2 | Jefe de proyecto | 04/09/2024 |





INTRODUCCIÓN



El presente documento tiene como objetivo detallar la información relevada en las reuniones con los usuarios líderes para la Implementación de la aplicación de Gestor Documentario.



El contenido de este documento de análisis funcional y arquitectura incluye el detalle de las funcionalidades de cada sección que conforman la aplicación de Gestor Documentario.



Objetivo



La etapa de implementación de la aplicación de Gestor Documentario tiene como objetivos principales:



Especificación de la Estructura de la aplicación de Gestor Documentario.

Especificación de las interfaces de usuario relacionadas a la estructura de contenido establecida.

Especificación de componentes nativos de Power Apps utilizados para la construcción de la aplicación de Gestor Documentario.

Mantener conectados e informados de forma sencilla y eficiente a todos los involucrados durante los procesos. 

Propiciar un mayor aprovechamiento de las tecnologías de la información y las comunicaciones de la entidad.

Mayor participación y colaboración de los colaboradores para la aplicación de Gestor Documentario.



Alcance



En esta sección se describirán los requerimientos obtenidos durante la entrevista de visión y alcance, además de la información referenciada al inicio del documento.





Requerimientos del Negocio



ABB requiere disponer de un aplicativo con un sistema óptimo para registrar toda la documentación que requiere el tipo de servicio que se le realizará a un cliente, del mismo modo, de acuerdo a este tipo de servicio tiene una especificación de carpetas en donde se guarden con las personas autorizadas los diferentes documentos del proyecto; esta interacción necesita siempre tener un control y estar registrada para lo cual también requieren una administración de estos servicios, el estado en que se encuentre, cambios y una vez finalizado verificar los documentos ingresados.



Esta herramienta permitirá mejorar la transparencia y registro de todas las actividades en un ambiente de trabajo único para toda la organización, impulsando la mejora de la información digital interna.



Requerimientos de Usuarios



A continuación, se detallan los requerimientos presentados y aprobados:





<!-- Tabla 3 convertida a formato Markdown. -->

| N° | Requerimiento |

| --- | --- |

| R-001 | Inicio de sesión en Power Apps |

| R-002 | Home del sistema |

| R-003 | Registro nuevo |

| R-004 | Bandeja de registros |

| R-005 | Visualización de registro seleccionado |

| R-006 | Aprobación, observación o rechazo de registro por Customer Support |

| R-007 | Aprobación u observación de registro por Controller |

| R-008 | Visualización de cambios al registro seleccionado |

| R-009 | Repositorio Documental |

| R-010 | Administración de plantillas |

| R-011 | Notificación de creación de nuevo Registro en Borrador por Sales Specialist |

| R-012 | Notificación de recordatorio de nuevo Registro en Borrador |

| R-013 | Notificación de envío a Aprobación de nuevo Registro por Sales Specialist |

| R-014 | Notificación de aprobación de Customer Support hacia el Controller |

| R-015 | Notificación de aprobación de Controller hacia los interesados |

| R-016 | Notificación de rechazo por Costumer Support o Controller |

| R-017 | Notificación de recordatorio de aprobación |

| R-018 | Notificación de proyecto cerrado |

| R-018 | Notificación al cancelar un registro |

| R-020 | Módulo de Administración |





Definiciones, Abreviaturas y acrónimos





<!-- Tabla 4 convertida a formato Markdown. -->

| CONCEPTO | Descripción |

| --- | --- |

| Sitios de publicación | Es una plantilla para crear sitios web. Esta plantilla permite facilitar la personalización gráfica de una interfaz de SharePoint. |

| Colección de sitios | Se refiere a un componente lógico de SharePoint, el cual está conformado por un sitio web raíz (sitio principal) y por uno o múltiples subsitios a través de los cuales se puede organizar y almacenar el contenido de un Portal. |

| Biblioteca | Es un repositorio de documentos de SharePoint. |

| Lista | Es un listado de registros de información en SharePoint. |

| Elemento web | Es un componente lógico en SharePoint que permite presentar información a través de una página web. Solicita un origen de datos (Biblioteca o lista) y presenta la información. El diseño de la presentación del elemento web puede ser personalizada. |

| Elemento web de filtro | Es un elemento web especial que permite capturar información del usuario actual (Ej. Departamento, Oficina, etc.) y en base a ese dato permite ejecutar un filtro sobre una lista o biblioteca para presentar los datos. |





Historias de Usuario



En esta sección, se explica detalladamente cada requerimiento de la aplicación de Gestor Documental de ABB, que serán representados como historias de usuarios:



HU-001 – Inicio de sesión en Power Apps





<!-- Tabla 5 convertida a formato Markdown. -->

| Inicio de Sesión | Inicio de Sesión |

| --- | --- |

| Numero:
HU-001 | Usuario:
Todos los usuarios |

| Nombre de la Historia:
Inicio de Sesión | Nombre de la Historia:
Inicio de Sesión |

| Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda tener la opción de ingresar a la aplicación de Cortesías comerciales, regalos y auspicios mediante Power Apps. | Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda tener la opción de ingresar a la aplicación de Cortesías comerciales, regalos y auspicios mediante Power Apps. |

| Observaciones:
Se hará uso de la plataforma Power Apps que direcciona al aplicativo (https://make.powerapps.com/).
Para la autentificación del usuario se requiere disponer de un dispositivo (Laptop, PC, Tablet) con conexión a internet y una cuenta con domino perteneciente a ABB.
La configuración del MFA (Multi-Factor Authentication) se realiza en el centro de administración Microsoft Entra, donde se elige que usuario tendrá esta doble autentificación. En el inicio de sesión será mediante una llamada telefónica o por mensaje de texto por usuario (opción al usuario de elegir cualquiera de las dos opciones o ninguna).
Al ingresar dependiendo del tipo de usuario (administrador total, gestor del portal o demás usuario) las opciones de Menú tendrán una interacción diferente. | Observaciones:
Se hará uso de la plataforma Power Apps que direcciona al aplicativo (https://make.powerapps.com/).
Para la autentificación del usuario se requiere disponer de un dispositivo (Laptop, PC, Tablet) con conexión a internet y una cuenta con domino perteneciente a ABB.
La configuración del MFA (Multi-Factor Authentication) se realiza en el centro de administración Microsoft Entra, donde se elige que usuario tendrá esta doble autentificación. En el inicio de sesión será mediante una llamada telefónica o por mensaje de texto por usuario (opción al usuario de elegir cualquiera de las dos opciones o ninguna).
Al ingresar dependiendo del tipo de usuario (administrador total, gestor del portal o demás usuario) las opciones de Menú tendrán una interacción diferente. |

| Interfaces: | Interfaces: |

| Interfaz de Inicio de Sesión:


Interfaz de Escribir Contraseña: | Interfaz de Inicio de Sesión:


Interfaz de Escribir Contraseña: |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El usuario ingresa a la plataforma | Power Apps presentara la página de iniciar sesión |

| El usuario ingrese con su correo de Power Platform y presione el botón “siguiente”. | Power Apps validara si el correo es válido, y nos redirigirá a la interfaz de ingresar la contraseña. |

| El usuario ingrese su contraseña y de clic sobre el botón “inicio de sesión” | Power Apps validara si la contraseña es válida, y nos emitirá una segunda confirmación a un número celular mediante una llamada. |

| El usuario confirme su inicio de sesión mediante su celular (Opcional). | Power Apps nos redirigirá a la interfaz de la aplicación. |

| Controles (Campos, Botones, etc.):
Correo Electrónico
Formato: “Input”, 
Tipo de dato: alfanumérico.
Validación: Solo permite ingresar correos electrónicos.
Visible: Siempre.
Contraseña
Formato: “Input”
Tipo de dato: alfanumérico.
Visible: Siempre.
Botón “Siguiente”
Formato: “Botón”
Acción: Valida si la cuenta ingresada existe.
Visible: Siempre.
Botón “Iniciar Sesión”
Formato: “Botón”
Acción: Valida si la contraseña es correcta e Inicia sesión en office 365.
Visible: Siempre. | Controles (Campos, Botones, etc.):
Correo Electrónico
Formato: “Input”, 
Tipo de dato: alfanumérico.
Validación: Solo permite ingresar correos electrónicos.
Visible: Siempre.
Contraseña
Formato: “Input”
Tipo de dato: alfanumérico.
Visible: Siempre.
Botón “Siguiente”
Formato: “Botón”
Acción: Valida si la cuenta ingresada existe.
Visible: Siempre.
Botón “Iniciar Sesión”
Formato: “Botón”
Acción: Valida si la contraseña es correcta e Inicia sesión en office 365.
Visible: Siempre. |





HU-002 – Home del sistema





<!-- Tabla 6 convertida a formato Markdown. -->

| home del sistema | home del sistema |

| --- | --- |

| Numero:
HU-002 | Usuario:
Todos los usuarios |

| Nombre de la Historia:
Home de la aplicación de Gestor Documentario | Nombre de la Historia:
Home de la aplicación de Gestor Documentario |

| Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda darme la bienvenida a la solución del aplicativo de Gestor Documentario. Además de tener acceso a las opciones del sistema (menú) y a cerrar mi sesión. | Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda darme la bienvenida a la solución del aplicativo de Gestor Documentario. Además de tener acceso a las opciones del sistema (menú) y a cerrar mi sesión. |

| Observaciones:
Se visualizará en 1 interfaz llamada “Home”
De acuerdo con el rol de usuario tendrá acceso a los siguientes módulos dentro del Home
Nuevo Registro: Sales Specialist, Customer support, Gestor Documental y Administrador Total.
Bandeja de Registros: Sales Specialist, Customer support, Gestor Documental y Administrador Total.
Repositorio Documental: Usuarios, Gestor Documental y Administrador Total
Mantenimiento de Plantillas: Gestor Documental y Administrador Total
Administración: Administrador Total | Observaciones:
Se visualizará en 1 interfaz llamada “Home”
De acuerdo con el rol de usuario tendrá acceso a los siguientes módulos dentro del Home
Nuevo Registro: Sales Specialist, Customer support, Gestor Documental y Administrador Total.
Bandeja de Registros: Sales Specialist, Customer support, Gestor Documental y Administrador Total.
Repositorio Documental: Usuarios, Gestor Documental y Administrador Total
Mantenimiento de Plantillas: Gestor Documental y Administrador Total
Administración: Administrador Total |

| Interfaz:
Home del Sistema: | Interfaz:
Home del Sistema: |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El usuario ingrese al aplicativo de Gestor Documentario. | Power Apps redirigirá a la interfaz “Home” donde se encontrarán las opciones del sistema de acuerdo con el rol. |

| El usuario aprieta el botón “Visitar” | El usuario ingresará al módulo correspondiente. |

| Controles (Campos, Botones, etc.):
Botón “visitar”
Formato: “Botón”
Acción: Direccionar al módulo indicado por el usuario.
Visible: Depende del rol.
Nombre Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Correo Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Rol Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre. | Controles (Campos, Botones, etc.):
Botón “visitar”
Formato: “Botón”
Acción: Direccionar al módulo indicado por el usuario.
Visible: Depende del rol.
Nombre Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Correo Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Rol Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre. |



HU-003 – Registro nuevo 





<!-- Tabla 7 convertida a formato Markdown. -->

| registro nuevo | registro nuevo |

| --- | --- |

| Numero:
HU-003 | Usuario:
Sales Specialist, Customer support, Gestor Documental y Administrador Total. |

| Nombre de la Historia:
Registro nuevo de servicio en el aplicativo | Nombre de la Historia:
Registro nuevo de servicio en el aplicativo |

| Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda registrar el servicio que se realizará de acuerdo con la Orden de Compra. | Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda registrar el servicio que se realizará de acuerdo con la Orden de Compra. |

| Observaciones:
Se contará con dos pestañas: una para los datos a completar y otra para cargar los adjuntos.
Para crear un registro como “Draft” debe contar como mínimo con la siguiente información:
Nombre del servicio o proyecto
Descripción del servicio o proyecto
Nro de OPP
Nro de Orden de compra
Al dar clic en Draft, el registro se guardará con estado “En borrador”
Se contará con tres tipos: Servicio, proyecto y Reventa 
Al seleccionar el tipo de servicio, internamente la aplicación determinar la plantilla a utilizar. Siendo una plantilla única por tipo de servicio.
Se adjuntará documentación en esta instancia, teniendo un límite de 10 documentos a adjuntar por defecto para la casilla otros.
Los documentos en adjunto solo pueden tener las siguiente extensión: .docx, .xlsx , .pdf , .jpg , .png. 
El registro puede ser guardado para futuramente desplegarlo al siguiente aprobador.
Para el pase al aprobador (submit) todos los campos son obligatorios con excepción de los adjuntos “otros”. El registro pasa a estado “En Revisión”. Notificando al primer aprobador. | Observaciones:
Se contará con dos pestañas: una para los datos a completar y otra para cargar los adjuntos.
Para crear un registro como “Draft” debe contar como mínimo con la siguiente información:
Nombre del servicio o proyecto
Descripción del servicio o proyecto
Nro de OPP
Nro de Orden de compra
Al dar clic en Draft, el registro se guardará con estado “En borrador”
Se contará con tres tipos: Servicio, proyecto y Reventa 
Al seleccionar el tipo de servicio, internamente la aplicación determinar la plantilla a utilizar. Siendo una plantilla única por tipo de servicio.
Se adjuntará documentación en esta instancia, teniendo un límite de 10 documentos a adjuntar por defecto para la casilla otros.
Los documentos en adjunto solo pueden tener las siguiente extensión: .docx, .xlsx , .pdf , .jpg , .png. 
El registro puede ser guardado para futuramente desplegarlo al siguiente aprobador.
Para el pase al aprobador (submit) todos los campos son obligatorios con excepción de los adjuntos “otros”. El registro pasa a estado “En Revisión”. Notificando al primer aprobador. |

| Interfaz: | Interfaz: |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El usuario presiona el botón “Nuevo Registro” en la interfaz “Home”. | La aplicación presentará la interfaz “Nuevo Registro”, que mostrará campos donde el usuario registrará, los datos del servicio a realizar de acuerdo con la Orden de Compra. |

| El usuario presiona en el botón “Draft” de la interfaz “Nuevo Registro”. | La Aplicación automáticamente se redirigirá a la interfaz “Home” habiendo guardado su registro con los documentos y datos llenados teniendo en cuenta siempre sus campos obligatorios, esta se enviará como notificación al creador y guardada con el estado de “En borrador”. |

| El usuario presiona en el botón “Volver” de la interfaz “Nuevo Registro”. | La Aplicación automáticamente se redirigirá a la interfaz “Home” |

| El usuario presiona el botón “Submit” en la interfaz “Nuevo Registro”. | La Aplicación automáticamente se redirigirá a la interfaz “Home” habiendo guardado su registro con los documentos y datos llenados teniendo en cuenta siempre sus campos obligatorios, esta será notificada al aprobador Customer Support y guardada con el estado de “En revisión” |

| El usuario presiona el botón “Información de proyecto” en la interfaz “Nuevo Registro”. | La Aplicación automáticamente mostrará la sección de datos de su registro. |

| El usuario presiona el botón “Adjuntar documento” en la interfaz “Nuevo Registro”. | La Aplicación automáticamente mostrará la sección de adjunción de documentos. |

| Controles (Campos, Botones, etc.):
Botón “Nuevo Registro”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Nuevo Registro”.
Visible: Siempre para el usuario.
Botón “Draft”
Formato: “Botón”
Acción: Redirecciona a la interfaz “Home”, habiendo guardado el registro en la lista correspondiente para su futuro despliegue, cambiando el estado de registro a “En borrador”
Visible: Siempre.
Botón “Submit”
Formato: “Botón”
Acción: Redirecciona a la interfaz “Home”, habiendo guardado el registro en la lista correspondiente y notificado a la persona Aprobadora cambiando el estado de registro a “En revisión”
Visible: Siempre.
Botón “Volver”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Home”.
Visible: Siempre.
Nombre Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Correo Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Rol Usuario
Formato: “Label”
Tipo de dato: Texto.
 No Editable
Visible: Siempre.
Creado Por
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Botón “Tipo Registro”
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de Registro que se realizará (servicio, proyecto o reventa).
Editable
Visible: Siempre.
Nombre del Servicio o Proyecto
Formato: “Input”
Tipo de dato: Texto.
Restricción: 30 caracteres
Editable
Visible: Siempre.
Descripción del Servicio o Proyecto
Formato: “Label”
Tipo de dato: Texto.
Restricción: 90 caracteres
Editable
Visible: Siempre.
Numero de OPP
Formato: “Input”
Tipo de dato: Texto.
Restricción: 20 caracteres
Editable
Visible: Siempre.
Numero de Orden de Compra
Formato: “Input”
Tipo de dato: Texto.
Restricción: 20 caracteres
Editable
Visible: Siempre.
Monto
Formato: “Input”
Tipo de dato: Texto numérico.
Editable
Visible: Siempre.
Botón “Tipo Moneda”
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de moneda que se realizará (USD, PEN, EURO).
Editable
Visible: Siempre.
Botón “Service Category”
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de service Category que se realizará.
Editable
Visible: Siempre.
Cliente
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el cliente a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Dueño de la orden
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el dueño de la orden a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Customer Support
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el Customer Support a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Controller
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el Controller a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Usuarios
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el/los usuarios a registrar.
Restricción: 10 usuarios
Editable
Visible: Siempre.
Botón “Adjuntar Propuesta técnica y comercial”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar orden de compra del cliente”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar Full Cost Model”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar check list de registro de oc”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar orden de venta”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar otros”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 10 adjuntos
Editable.
Visible: Siempre. | Controles (Campos, Botones, etc.):
Botón “Nuevo Registro”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Nuevo Registro”.
Visible: Siempre para el usuario.
Botón “Draft”
Formato: “Botón”
Acción: Redirecciona a la interfaz “Home”, habiendo guardado el registro en la lista correspondiente para su futuro despliegue, cambiando el estado de registro a “En borrador”
Visible: Siempre.
Botón “Submit”
Formato: “Botón”
Acción: Redirecciona a la interfaz “Home”, habiendo guardado el registro en la lista correspondiente y notificado a la persona Aprobadora cambiando el estado de registro a “En revisión”
Visible: Siempre.
Botón “Volver”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Home”.
Visible: Siempre.
Nombre Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Correo Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Rol Usuario
Formato: “Label”
Tipo de dato: Texto.
 No Editable
Visible: Siempre.
Creado Por
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Botón “Tipo Registro”
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de Registro que se realizará (servicio, proyecto o reventa).
Editable
Visible: Siempre.
Nombre del Servicio o Proyecto
Formato: “Input”
Tipo de dato: Texto.
Restricción: 30 caracteres
Editable
Visible: Siempre.
Descripción del Servicio o Proyecto
Formato: “Label”
Tipo de dato: Texto.
Restricción: 90 caracteres
Editable
Visible: Siempre.
Numero de OPP
Formato: “Input”
Tipo de dato: Texto.
Restricción: 20 caracteres
Editable
Visible: Siempre.
Numero de Orden de Compra
Formato: “Input”
Tipo de dato: Texto.
Restricción: 20 caracteres
Editable
Visible: Siempre.
Monto
Formato: “Input”
Tipo de dato: Texto numérico.
Editable
Visible: Siempre.
Botón “Tipo Moneda”
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de moneda que se realizará (USD, PEN, EURO).
Editable
Visible: Siempre.
Botón “Service Category”
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de service Category que se realizará.
Editable
Visible: Siempre.
Cliente
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el cliente a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Dueño de la orden
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el dueño de la orden a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Customer Support
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el Customer Support a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Controller
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el Controller a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Usuarios
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el/los usuarios a registrar.
Restricción: 10 usuarios
Editable
Visible: Siempre.
Botón “Adjuntar Propuesta técnica y comercial”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar orden de compra del cliente”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar Full Cost Model”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar check list de registro de oc”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar orden de venta”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar otros”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 10 adjuntos
Editable.
Visible: Siempre. |



HU-004 – Bandeja de registros





<!-- Tabla 8 convertida a formato Markdown. -->

| Bandeja de registros | Bandeja de registros |

| --- | --- |

| Numero:
HU-004 | Usuario:
Sales Specialist, Customer support, Usuarios, Gestor Documental y Administrador Total. |

| Nombre de la Historia:
Bandeja de registros | Nombre de la Historia:
Bandeja de registros |

| Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda ver todos los registros que se han realizado. | Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda ver todos los registros que se han realizado. |

| Observaciones:
La interfaz debe mostrar en la sección superior las opciones de filtro y en la inferior el cuadro con la lista de registros.
Los usuarios podrán visualizar los registros de acuerdo a su rol:
Customer support: Puede visualizar todos los registros en cualquier estado
Sales specialist: Puede visualizar solo sus registros en cualquier estado
Controller: Puede visualizar los registros en estado “En revisión” y “En proceso”
Usuarios: Solo pueden ver los registros donde intervienen con estado “En proceso”
Gestor de portal: Puede visualizar todos los registros en cualquier estado
Administrador total: Puede visualizar todos los registros en cualquier estado
La interfaz debe poder tener una búsqueda de los registros por tipo (Servicio, proyecto o reventa), 
La interfaz debe poder tener una búsqueda de los registros por número de OPP
La interfaz debe poder tener una búsqueda de los registros por número de Orden de Compra
La interfaz debe poder filtrar por Fecha de registro
La interfaz debe poder filtrar por estado
La interfaz debe poder filtrar por Cliente
Se puede realizar múltiples filtros a la vez.
La visualización de los registros será del más actual al más antiguo. 
La tabla de registros solo visualizara los siguientes campos:  Numero de registro, Nombre del servicio, Cliente, Nro de OPP, Nro OC, Estado, Tipo, Acciones
Opciones dentro de “Acciones”: Repositorio documental, Visualizar, Log, Cancelar
El botón “Repositorio Documenta” te redirecciona al modulo con las carpetas del proyecto/servicio.
Botón de Excel para exportar los registros de la tabla
Estados de los registros:
En borrador: Cuando el Sales specialist crea un registro y aun no lo envía a aprobación. Presiona botón “Draft”
En revisión: Estado después de enviar el registro al primer aprobador. Al presionar “submit”.
 Aprobado: Cuando el Customer Support aprobó (primer aprobador)
En proceso: Cuando el Controller aprobó (segundo y último aprobador
En observación:  Cuando el Customer Support o controller rechazan el registro y se devuelve al Sales Specialist para la revisión. 
Cancelado: Cuando el usuario creador, administrador total o gestor del portal decide cancelar el registro en estado borrador. 
Servicio/Proyecto Cancelado: Cuando el customer support, Administrador total o Gestor del portal decide cancelar un registro en estado “Aprobado”.  
Cerrado: Cuando el Customer Support o usuarios que fueron definidor para cargar documentos deciden cerrar el registro. | Observaciones:
La interfaz debe mostrar en la sección superior las opciones de filtro y en la inferior el cuadro con la lista de registros.
Los usuarios podrán visualizar los registros de acuerdo a su rol:
Customer support: Puede visualizar todos los registros en cualquier estado
Sales specialist: Puede visualizar solo sus registros en cualquier estado
Controller: Puede visualizar los registros en estado “En revisión” y “En proceso”
Usuarios: Solo pueden ver los registros donde intervienen con estado “En proceso”
Gestor de portal: Puede visualizar todos los registros en cualquier estado
Administrador total: Puede visualizar todos los registros en cualquier estado
La interfaz debe poder tener una búsqueda de los registros por tipo (Servicio, proyecto o reventa), 
La interfaz debe poder tener una búsqueda de los registros por número de OPP
La interfaz debe poder tener una búsqueda de los registros por número de Orden de Compra
La interfaz debe poder filtrar por Fecha de registro
La interfaz debe poder filtrar por estado
La interfaz debe poder filtrar por Cliente
Se puede realizar múltiples filtros a la vez.
La visualización de los registros será del más actual al más antiguo. 
La tabla de registros solo visualizara los siguientes campos:  Numero de registro, Nombre del servicio, Cliente, Nro de OPP, Nro OC, Estado, Tipo, Acciones
Opciones dentro de “Acciones”: Repositorio documental, Visualizar, Log, Cancelar
El botón “Repositorio Documenta” te redirecciona al modulo con las carpetas del proyecto/servicio.
Botón de Excel para exportar los registros de la tabla
Estados de los registros:
En borrador: Cuando el Sales specialist crea un registro y aun no lo envía a aprobación. Presiona botón “Draft”
En revisión: Estado después de enviar el registro al primer aprobador. Al presionar “submit”.
 Aprobado: Cuando el Customer Support aprobó (primer aprobador)
En proceso: Cuando el Controller aprobó (segundo y último aprobador
En observación:  Cuando el Customer Support o controller rechazan el registro y se devuelve al Sales Specialist para la revisión. 
Cancelado: Cuando el usuario creador, administrador total o gestor del portal decide cancelar el registro en estado borrador. 
Servicio/Proyecto Cancelado: Cuando el customer support, Administrador total o Gestor del portal decide cancelar un registro en estado “Aprobado”.  
Cerrado: Cuando el Customer Support o usuarios que fueron definidor para cargar documentos deciden cerrar el registro. |

| Interfaz:
Bandeja de registros con filtros:
  

Modal de validación al cancelar un registro: | Interfaz:
Bandeja de registros con filtros:
  

Modal de validación al cancelar un registro: |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El usuario presiona en la opción “Lista de Registros” de las opciones de la interfaz “Home” | La Aplicación presentará la interfaz “Lista de registros”, que mostrará información de todos los registros realizados por el usuario Sales Specialist, si es Customer Support o Controller de acuerdo con si el estado les compete o en caso ser administrador todos los registros hechos por todos los usuarios. |

| El usuario presiona en el botón “Volver” de la interfaz “Lista de Registros”. | La Aplicación automáticamente se redirigirá a la interfaz “Home” |

| El usuario ingresa texto en el campo Número de OPP de la sección filtrar. | La Aplicación filtrará los registros de acuerdo con los que coincidan con el número de OPP |

| El usuario ingresa texto en el campo Número de Orden de Compra de la sección filtrar. | La Aplicación filtrará los registros de acuerdo con los que coincidan con el número de Orden de Compra |

| El usuario ingresa tipo de registro en la lista de tipo de registros de la sección filtrar. | La Aplicación filtrará los registros según los que coincidan con el tipo de registro seleccionado. |

| El usuario ingresa estado en la lista de estados de la sección filtrar. | La Aplicación filtrará los registros según el tipo de estado seleccionado. |

| El usuario ingresa la fecha de registro en la sección filtrar | La Aplicación filtrará los registros de acuerdo con los que coincidan con la fecha de registro. |

| El usuario ingresa el cliente en la sección filtrar. | La Aplicación filtrará los registros de acuerdo con los que coincidan el cliente seleccionado. |

| El usuario selecciona el botón Exportar Excel. | La Aplicación automáticamente abrirá una ventana para seleccionar donde guardar la exportación del Excel con todos los registros |

| El usuario selecciona el botón Visualizar de un registro. | La Aplicación automáticamente se redirigirá a la interfaz “Visualizar Registro” |

| El usuario selecciona el botón Log de un registro. | La Aplicación automáticamente mostrará un modal con la interfaz “Log del Registro” |

| El usuario selecciona el botón Cancelar de un registro. | La Aplicación automáticamente abrirá un pop up para verificar si deseas cancelar el registro y añadir un comentario/motivo. |

| El usuario selecciona el botón Aceptar del pop up “Cancelar Registro” | La Aplicación automáticamente cambiará el registro al estado “Cancelado”, enviando una notificación al creador del registro con el motivo. |

| El usuario selecciona el botón Cancelar del pop up “Cancelar Registro” | La Aplicación automáticamente ocultará el pop up para poder seguir interactuando con la interfaz “Lista de registros” |

| Controles (Campos, Botones, etc.):
Botón “Bandeja de Registros”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Bandeja de registros”.
Visible: Siempre.
Botón “Volver”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Home”.
Visible: Siempre.
Nombre Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Correo Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Rol Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Campo “Número de OPP”
Formato: “Input Text”
Acción: Filtrar registros de acuerdo con la palabra ingresada coincidiendo al número de OPP.
Visible: Siempre.
Campo “Número de Orden de Compra”
Formato: “Input Text”
Acción: Filtrar registros de acuerdo con la palabra ingresada coincidiendo al número de Orden de Compra.
Visible: Siempre.
Botón “Tipo de Registro”
Formato: “Cuadro Desplegable”
Acción: Filtrar los registros que coincidan con la opción escogida de una lista de todos los tipos de registro. 
Visible: Siempre.
Botón “Estado”
Formato: “Cuadro Desplegable”
Acción: Filtrar los registros que coincidan con la opción escogida de una lista de todos los tipos de estado. 
Visible: Siempre.
Botón “Fecha de Registro”
Formato: “Date”
Acción: Despliega una ventana para escoger la fecha inicial a buscar.
Visible: Siempre.
Botón “Cliente”
Formato: “Cuadro desplegable”
Acción: Filtrar los registros que coincidan con la opción escogida de una lista
Visible: Siempre.
Botón “Exportar”
Formato: “Botón”
Acción: Abrirá una ventana para buscar donde guardar la exportación de todos los registros.
Visible: Siempre.
Botón “Visualizar Registro”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Visualizar Registro”.
Visible: Siempre en cada registro.
Botón “Log del Registro”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Log del Registro”.
Visible: Siempre en cada registro.
Botón “Cancelar Registro”
Formato: “Botón”
Acción: Abre el pop up de “Cancelar Registro”.
Visible: Siempre en cada registro.
Motivo del pop up “Cancelar Registro”
Formato: “Input”
Tipo de dato: Texto.
Visible: Al presionar botón Cancelar Registro.
Botón “Aceptar” del pop up “Cancelar Registro”
Formato: “Botón”
Acción: Cambiará el estado del registro a “Cancelado” y enviará una notificación al creador con el motivo de cancelación
Visible: Al presionar botón Cancelar Registro.
Botón “Cancelar” del pop up “Cancelar Registro”
Formato: “Botón”
Acción: Ocultará el pop up para poder seguir interactuando con la interfaz “Lista de Registros”
Visible: Al presionar botón Cancelar Registro.
Lista de Registros
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Siempre. | Controles (Campos, Botones, etc.):
Botón “Bandeja de Registros”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Bandeja de registros”.
Visible: Siempre.
Botón “Volver”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Home”.
Visible: Siempre.
Nombre Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Correo Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Rol Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Campo “Número de OPP”
Formato: “Input Text”
Acción: Filtrar registros de acuerdo con la palabra ingresada coincidiendo al número de OPP.
Visible: Siempre.
Campo “Número de Orden de Compra”
Formato: “Input Text”
Acción: Filtrar registros de acuerdo con la palabra ingresada coincidiendo al número de Orden de Compra.
Visible: Siempre.
Botón “Tipo de Registro”
Formato: “Cuadro Desplegable”
Acción: Filtrar los registros que coincidan con la opción escogida de una lista de todos los tipos de registro. 
Visible: Siempre.
Botón “Estado”
Formato: “Cuadro Desplegable”
Acción: Filtrar los registros que coincidan con la opción escogida de una lista de todos los tipos de estado. 
Visible: Siempre.
Botón “Fecha de Registro”
Formato: “Date”
Acción: Despliega una ventana para escoger la fecha inicial a buscar.
Visible: Siempre.
Botón “Cliente”
Formato: “Cuadro desplegable”
Acción: Filtrar los registros que coincidan con la opción escogida de una lista
Visible: Siempre.
Botón “Exportar”
Formato: “Botón”
Acción: Abrirá una ventana para buscar donde guardar la exportación de todos los registros.
Visible: Siempre.
Botón “Visualizar Registro”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Visualizar Registro”.
Visible: Siempre en cada registro.
Botón “Log del Registro”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Log del Registro”.
Visible: Siempre en cada registro.
Botón “Cancelar Registro”
Formato: “Botón”
Acción: Abre el pop up de “Cancelar Registro”.
Visible: Siempre en cada registro.
Motivo del pop up “Cancelar Registro”
Formato: “Input”
Tipo de dato: Texto.
Visible: Al presionar botón Cancelar Registro.
Botón “Aceptar” del pop up “Cancelar Registro”
Formato: “Botón”
Acción: Cambiará el estado del registro a “Cancelado” y enviará una notificación al creador con el motivo de cancelación
Visible: Al presionar botón Cancelar Registro.
Botón “Cancelar” del pop up “Cancelar Registro”
Formato: “Botón”
Acción: Ocultará el pop up para poder seguir interactuando con la interfaz “Lista de Registros”
Visible: Al presionar botón Cancelar Registro.
Lista de Registros
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Siempre. |



HU-005 – Visualización de registro seleccionado 





<!-- Tabla 9 convertida a formato Markdown. -->

| visualización del registro | visualización del registro |

| --- | --- |

| Numero:
HU-005 | Usuario:
Sales Specialist, Customer support, Gestor Documental y Administrador Total. |

| Nombre de la Historia:
Visualización de registro seleccionado | Nombre de la Historia:
Visualización de registro seleccionado |

| Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda ver a detalle del registro que seleccione. | Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda ver a detalle del registro que seleccione. |

| Observaciones:
Cada registro tendrá un apartado del ícono para poder ingresar a esta interfaz.
 La interfaz debe poder visualizar a detalle tanto el registro como los documentos adheridos a este.
Los registros se encontrarán en modo lectura cuando el registro se encuentra en todos los estados excepto “Borrador”
Si se encuentra en estado “Borrador” y es el usuario creador podrá editar los registros.
Siempre estará activa esta interfaz sin dependencias. | Observaciones:
Cada registro tendrá un apartado del ícono para poder ingresar a esta interfaz.
 La interfaz debe poder visualizar a detalle tanto el registro como los documentos adheridos a este.
Los registros se encontrarán en modo lectura cuando el registro se encuentra en todos los estados excepto “Borrador”
Si se encuentra en estado “Borrador” y es el usuario creador podrá editar los registros.
Siempre estará activa esta interfaz sin dependencias. |

| Interfaz:
Modo edición en estado “Borrador” para el usuario creador:
 
 
Modo solo visualización, sin edición: | Interfaz:
Modo edición en estado “Borrador” para el usuario creador:
 
 
Modo solo visualización, sin edición: |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El usuario presiona en el ícono de “Ver” de un registro seleccionado en la interfaz “Lista de Registros”. | La Aplicación presentará una interfaz “Visualización del registro” donde se visualizará la data completa del registro seleccionado. |

| El usuario presiona en el botón “Volver” de la interfaz “Visualización del registro” | La Aplicación automáticamente se redirigirá a la interfaz “Lista de Registros” |

| Controles (Campos, Botones, etc.):
Botón “Visualizar Registro”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Visualizar Registro”.
Visible: Siempre en cada registro de la interfaz “Bandeja de registros”.
Botón “Draft”
Formato: “Botón”
Acción: Redirecciona a la interfaz “Home”, habiendo guardado el registro en la lista correspondiente para su futuro despliegue, cambiando el estado de registro a “En borrador”
Visible: Siempre.
Botón “Submit”
Formato: “Botón”
Acción: Redirecciona a la interfaz “Home”, habiendo guardado el registro en la lista correspondiente y notificado a la persona Aprobadora cambiando el estado de registro a “En revisión”
Visible: Siempre.
Botón “Volver”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Bandeja de Registros”.
Visible: Siempre.
Nombre Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Correo Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Rol Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Creado Por
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Botón “Tipo Registro”
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de Registro que se realizará (servicio, proyecto o reventa).
Editable
Visible: Siempre.
Nombre del Servicio o Proyecto
Formato: “Input”
Tipo de dato: Texto.
Restricción: 30 caracteres
Editable
Visible: Siempre.
Descripción del Servicio o Proyecto
Formato: “Label”
Tipo de dato: Texto.
Restricción: 90 caracteres
Editable
Visible: Siempre.
Numero de OPP
Formato: “Input”
Tipo de dato: Texto.
Restricción: 20 caracteres
Editable
Visible: Siempre.
Numero de Orden de Compra
Formato: “Input”
Tipo de dato: Texto.
Restricción: 20 caracteres
Editable
Visible: Siempre.
Monto
Formato: “Input”
Tipo de dato: Texto numérico.
Editable
Visible: Siempre.
Botón “Tipo Moneda”
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de moneda que se realizará (USD, PEN, EURO).
Editable
Visible: Siempre.
Botón “Service Category”
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de service Category que se realizará.
Editable
Visible: Siempre.
Cliente
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el cliente a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Dueño de la orden
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el dueño de la orden a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Customer Support
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el Customer Support a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Controller
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el Controller a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Usuarios
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el/los usuarios a registrar.
Restricción: 10 usuarios
Editable
Visible: Siempre.
Botón “Adjuntar Propuesta técnica y comercial”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar orden de compra del cliente”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar Full Cost Model”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar check list de registro de oc”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar orden de venta”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar otros”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 10 adjuntos
Editable.
Visible: Siempre. | Controles (Campos, Botones, etc.):
Botón “Visualizar Registro”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Visualizar Registro”.
Visible: Siempre en cada registro de la interfaz “Bandeja de registros”.
Botón “Draft”
Formato: “Botón”
Acción: Redirecciona a la interfaz “Home”, habiendo guardado el registro en la lista correspondiente para su futuro despliegue, cambiando el estado de registro a “En borrador”
Visible: Siempre.
Botón “Submit”
Formato: “Botón”
Acción: Redirecciona a la interfaz “Home”, habiendo guardado el registro en la lista correspondiente y notificado a la persona Aprobadora cambiando el estado de registro a “En revisión”
Visible: Siempre.
Botón “Volver”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Bandeja de Registros”.
Visible: Siempre.
Nombre Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Correo Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Rol Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Creado Por
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Botón “Tipo Registro”
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de Registro que se realizará (servicio, proyecto o reventa).
Editable
Visible: Siempre.
Nombre del Servicio o Proyecto
Formato: “Input”
Tipo de dato: Texto.
Restricción: 30 caracteres
Editable
Visible: Siempre.
Descripción del Servicio o Proyecto
Formato: “Label”
Tipo de dato: Texto.
Restricción: 90 caracteres
Editable
Visible: Siempre.
Numero de OPP
Formato: “Input”
Tipo de dato: Texto.
Restricción: 20 caracteres
Editable
Visible: Siempre.
Numero de Orden de Compra
Formato: “Input”
Tipo de dato: Texto.
Restricción: 20 caracteres
Editable
Visible: Siempre.
Monto
Formato: “Input”
Tipo de dato: Texto numérico.
Editable
Visible: Siempre.
Botón “Tipo Moneda”
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de moneda que se realizará (USD, PEN, EURO).
Editable
Visible: Siempre.
Botón “Service Category”
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de service Category que se realizará.
Editable
Visible: Siempre.
Cliente
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el cliente a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Dueño de la orden
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el dueño de la orden a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Customer Support
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el Customer Support a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Controller
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el Controller a registrar.
Restricción: 1 solo usuario
Editable
Visible: Siempre.
Usuarios
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el/los usuarios a registrar.
Restricción: 10 usuarios
Editable
Visible: Siempre.
Botón “Adjuntar Propuesta técnica y comercial”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar orden de compra del cliente”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar Full Cost Model”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar check list de registro de oc”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar orden de venta”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 1 adjunto
Editable.
Visible: Siempre.
Botón “Adjuntar otros”
Formato: “Botón Adjunto”
Acción: Abrirá una ventana para seleccionar el documento a adjuntar.
Restricción: 10 adjuntos
Editable.
Visible: Siempre. |



HU-006 – Aprobación o rechazo de registro por Customer Support





<!-- Tabla 10 convertida a formato Markdown. -->

| CUSTOMER SUPPORT | CUSTOMER SUPPORT |

| --- | --- |

| Numero:
HU-006 | Usuario:
Customer Support |

| Nombre de la Historia:
Aprobación o rechazo de registro por Customer Support | Nombre de la Historia:
Aprobación o rechazo de registro por Customer Support |

| Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda aprobar, observar o rechazar el registro. | Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda aprobar, observar o rechazar el registro. |

| Observaciones:
El customer support contará con la opción de aprobar o rechazar cuando el registro se encuentre en estado “En revisión”
Se ingresa a través del icono visualización en la Bandeja de registros
Los datos del registro se encontrarán solo en modo lectura
Contará con dos botones:
Aprobar: Se abrirá un modal de validación donde se podrá ingresar un documento (no obligatorio) que se guardará si se envía como aprobado. El estado del registro pasa a ser “Aprobado”
Rechazar: Se abrirá un modal de validación donde se podrá ingresar un comentario que se guardará si se envía como rechazado. El estado del registro pasa a ser “En observación”

Solo se podrá subir un solo archivo al aprobar.
El archivo tendrá un peso máximo de 10MB. | Observaciones:
El customer support contará con la opción de aprobar o rechazar cuando el registro se encuentre en estado “En revisión”
Se ingresa a través del icono visualización en la Bandeja de registros
Los datos del registro se encontrarán solo en modo lectura
Contará con dos botones:
Aprobar: Se abrirá un modal de validación donde se podrá ingresar un documento (no obligatorio) que se guardará si se envía como aprobado. El estado del registro pasa a ser “Aprobado”
Rechazar: Se abrirá un modal de validación donde se podrá ingresar un comentario que se guardará si se envía como rechazado. El estado del registro pasa a ser “En observación”

Solo se podrá subir un solo archivo al aprobar.
El archivo tendrá un peso máximo de 10MB. |

| Interfaz: | Interfaz: |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El Customer Support presiona en el ícono “visualizar” del registro seleccionado de la interfaz “Lista de Registros” con estado “En revisión” | La Aplicación abrirá el registro en modo lectura con 2 botones para aprobar o rechazar. |

| El usuario presiona el botón “Aprobar” | La Aplicación ingresará una ventana emergente como validación con 2 opciones sí y no. También podrá cargar un documento (no obligatorio). El estado del registro cambia a “Aprobado” |

| El usuario presiona el botón “Rechazar” | La Aplicación ingresará una ventana emergente como validación con 2 opciones sí y no. También podrá coloca run comentario. El estado del registro cambia a “En observación” |

| El usuario presiona el botón “atrás” | La Aplicación redireccionará a la interfaz “Lista de Registros” |

| Controles (Campos, Botones, etc.):
Ícono “Aceptar” 
Formato: “Botón”, 
Acción: Abre modal para aprobar.
Visible: Siempre visible para Customer Support
Botón “Rechazar”
Formato: “Boto”, 
Acción: Abre modal para rechazar.
Visible: Siempre para Customer Support
Botón “Si”
Formato: “botón”, 
Acción: Aprueba la acción regresando a la bandeja de registros y cambiando el estado. De acuerdo a la resolución indicada que a su vez disparará una notificación a la(s) persona(s) correspondiente(s).

Visible: Siempre para Customer Support
Botón “No”
Formato: “botón”, 
Acción: Retrocede al detalle del registro.
Visible: Siempre para Customer Support
Botón “Volver”
Formato: “Botón”, 
Acción: Redireccionar a la interfaz “Lista de Registros”.
Visible: Siempre | Controles (Campos, Botones, etc.):
Ícono “Aceptar” 
Formato: “Botón”, 
Acción: Abre modal para aprobar.
Visible: Siempre visible para Customer Support
Botón “Rechazar”
Formato: “Boto”, 
Acción: Abre modal para rechazar.
Visible: Siempre para Customer Support
Botón “Si”
Formato: “botón”, 
Acción: Aprueba la acción regresando a la bandeja de registros y cambiando el estado. De acuerdo a la resolución indicada que a su vez disparará una notificación a la(s) persona(s) correspondiente(s).

Visible: Siempre para Customer Support
Botón “No”
Formato: “botón”, 
Acción: Retrocede al detalle del registro.
Visible: Siempre para Customer Support
Botón “Volver”
Formato: “Botón”, 
Acción: Redireccionar a la interfaz “Lista de Registros”.
Visible: Siempre |



HU-007 – Aprobación u observación de registro por Controller





<!-- Tabla 11 convertida a formato Markdown. -->

| cONTROLLER | cONTROLLER |

| --- | --- |

| Numero:
HU-007 | Usuario:
Controller |

| Nombre de la Historia:
Aprobación u observación de registro por Controller | Nombre de la Historia:
Aprobación u observación de registro por Controller |

| Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda aprobar u observar el registro. | Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda aprobar u observar el registro. |

| Observaciones:
El Controller contará con la opción de aprobar o rechazar cuando el registro se encuentre en estado “Aprobado”
Se ingresa a través del icono visualización en la Bandeja de registros
Los datos del registro se encontrarán solo en modo lectura
Contará con dos botones:
Aprobar: Se abrirá un modal de validación. El estado del registro pasa a ser “En proceso”
Rechazar: Se abrirá un modal de validación donde se podrá ingresar un comentario que se guardará si se envía como rechazado. El estado del registro pasa a ser “En observación”
Si el registro se encuentra en estado “En observación” puede ser enviado a aprobación por el sale specialist o aprobado por el Customer support. 
Después de observado, si es aprobado por el Customer support, no sería necesario la interacción del Sales specialist. 
Se encontrará activa la pestaña de “Aprobación” donde se encontrará el documento cargado por el customer support en una etapa anterior. Vista modo lectura y habilitado para descargar el documento. | Observaciones:
El Controller contará con la opción de aprobar o rechazar cuando el registro se encuentre en estado “Aprobado”
Se ingresa a través del icono visualización en la Bandeja de registros
Los datos del registro se encontrarán solo en modo lectura
Contará con dos botones:
Aprobar: Se abrirá un modal de validación. El estado del registro pasa a ser “En proceso”
Rechazar: Se abrirá un modal de validación donde se podrá ingresar un comentario que se guardará si se envía como rechazado. El estado del registro pasa a ser “En observación”
Si el registro se encuentra en estado “En observación” puede ser enviado a aprobación por el sale specialist o aprobado por el Customer support. 
Después de observado, si es aprobado por el Customer support, no sería necesario la interacción del Sales specialist. 
Se encontrará activa la pestaña de “Aprobación” donde se encontrará el documento cargado por el customer support en una etapa anterior. Vista modo lectura y habilitado para descargar el documento. |

| Interfaz: | Interfaz: |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El Controller presiona en el ícono “visualizar” del registro seleccionado de la interfaz “Lista de Registros” con estado “Aprobado” | La Aplicación abrirá el registro en modo lectura con 2 botones para aprobar o rechazar. |

| El usuario presiona el botón “Aprobar” | La Aplicación ingresará una ventana emergente como validación con 2 opciones sí y no. El estado del registro cambia a “En proceso” |

| El usuario presiona el botón “Rechazar” | La Aplicación ingresará una ventana emergente como validación con 2 opciones sí y no. También podrá coloca run comentario. El estado del registro cambia a “En observación” |

| El usuario presiona el botón “atrás” | La Aplicación redireccionará a la interfaz “Lista de Registros” |

| El usuario presiona la pestaña “Aprobación” | La Aplicación abrirá la pestaña donde se encuentra el documento cargado por el customer support para su descarga. |

| Controles (Campos, Botones, etc.):
Ícono “Aceptar” 
Formato: “Botón”, 
Acción: Abre modal para aprobar.
Visible: Siempre visible para Controller
Botón “Rechazar”
Formato: “Boto”, 
Acción: Abre modal para rechazar.
Visible: Siempre para Controller
Botón “Si”
Formato: “Botón”, 
Acción: Aprueba la acción regresando a la bandeja de registros y cambiando el estado. De acuerdo con la resolución indicada que a su vez disparará una notificación a la(s) persona(s) correspondiente(s).
Visible: Siempre para Controller
Botón “No”
Formato: “Botón”, 
Acción: Retrocede al detalle del registro.
Visible: Siempre para Controller
Botón “Volver”
Formato: “Botón”, 
Acción: Redireccionar a la interfaz “Lista de Registros”.
Visible: Siempre | Controles (Campos, Botones, etc.):
Ícono “Aceptar” 
Formato: “Botón”, 
Acción: Abre modal para aprobar.
Visible: Siempre visible para Controller
Botón “Rechazar”
Formato: “Boto”, 
Acción: Abre modal para rechazar.
Visible: Siempre para Controller
Botón “Si”
Formato: “Botón”, 
Acción: Aprueba la acción regresando a la bandeja de registros y cambiando el estado. De acuerdo con la resolución indicada que a su vez disparará una notificación a la(s) persona(s) correspondiente(s).
Visible: Siempre para Controller
Botón “No”
Formato: “Botón”, 
Acción: Retrocede al detalle del registro.
Visible: Siempre para Controller
Botón “Volver”
Formato: “Botón”, 
Acción: Redireccionar a la interfaz “Lista de Registros”.
Visible: Siempre |



HU-008 – Visualización de cambios al registro seleccionado



<!-- Tabla 12 convertida a formato Markdown. -->

| seguimiento de cambios | seguimiento de cambios |

| --- | --- |

| Numero:
HU-008 | Usuario:
Sales Specialist, Customer support, Gestor Documental y Administrador Total. |

| Nombre de la Historia:
Seguimiento de cambios al registro seleccionado | Nombre de la Historia:
Seguimiento de cambios al registro seleccionado |

| Descripción: 
Como Administrador deseo poder visualizar una interfaz donde pueda visualizar los cambios realizados al registro que seleccione. | Descripción: 
Como Administrador deseo poder visualizar una interfaz donde pueda visualizar los cambios realizados al registro que seleccione. |

| Observaciones:
Cada registro tendrá un apartado del ícono dentro de la casilla de acciones para poder ingresar al modal.
Solo se podrá visualizar estos cambios, mas no se podrá editar de ninguna manera.
Solo se podrá acceder a esta interfaz siempre y cuando este activa para el registro, lo cual depende del rol.
Los datos que mostrará: Acción, Usuario modificador, fecha, Comentario (Rechazo), de qué estado viene a qué estado cambia. | Observaciones:
Cada registro tendrá un apartado del ícono dentro de la casilla de acciones para poder ingresar al modal.
Solo se podrá visualizar estos cambios, mas no se podrá editar de ninguna manera.
Solo se podrá acceder a esta interfaz siempre y cuando este activa para el registro, lo cual depende del rol.
Los datos que mostrará: Acción, Usuario modificador, fecha, Comentario (Rechazo), de qué estado viene a qué estado cambia. |

| Interfaz | Interfaz |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El administrador presiona en la opción “Seguimiento de log” del registro seleccionado de la interfaz “Lista de Registros” | La Aplicación mostrará un modal donde se encuentra la información de todos los cambios que se haya hecho al registro con sus detalles como fecha, usuario, comentario. |

| El usuario presiona el botón “X” del modal | La Aplicación redireccionará a la interfaz “Lista de Registros” |



Controles (Campos, Botones, etc.):

Ícono “Seguimiento de log” 

Formato: “Botón”, 

Acción: Abre modal de seguimiento.

Visible: Siempre 

Botón “X”

Formato: “botón”, 

Acción: Redirecciona a la interfaz Lista de registros.

Visible: Siempre 

HU-009 – Repositorio Documental



<!-- Tabla 13 convertida a formato Markdown. -->

| ADMINISTRACIÓN DE PLANTILLAS | ADMINISTRACIÓN DE PLANTILLAS |

| --- | --- |

| Numero:
HU-009 | Usuario:
Usuarios, Gestor del Portal y Administrador |

| Nombre de la Historia:
Repositorio Documental | Nombre de la Historia:
Repositorio Documental |

| Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda visualizar los repositorios documentales de acuerdo con mis proyectos asignados. | Descripción: 
Como usuario deseo poder visualizar una interfaz donde pueda visualizar los repositorios documentales de acuerdo con mis proyectos asignados. |

| Observaciones:
Se ingresará desde la opción “Repositorio Documental” en el Home. Pueden ingresar los usuarios, Gestor del Portal y el Administrador Total.
Dentro del módulo de acuerdo con el tipo de usuario se le mostrará sus proyectos asignados, en caso de ser Administrador Total se le mostrará todos los registros.
Solo se puede navegar por proyecto asignado escogido
Se puede filtrar por tipo de proyecto.
Se cuenta con un buscador para ubicar el proyecto/servicio dentro de la relación según asignación.
Se puede subir archivos en cualquier de los 2 niveles del árbol del proyecto. Las extensiones para los archivos permitidos son: pdf, txt, doc, docx, xlsx, xlsm ,xls, pptx,  jpg,png,gif,bmp,mp4,avi,mov,flv, zip, rar, tar, gz
Se puede agregar nuevas carpetas al árbol documentario en cualquiera de los 2 niveles.
El Reporte en Excel solo se visualizará al escoger un proyecto
El añadir carpeta solo se visualizará al escoger un proyecto/servicio
Se puede descargar solo archivo por archivo de cada carpeta mas no todo lo que contiene una carpeta
Se puede eliminar archivos mas no carpetas que sean por defecto, las carpetas agregadas solo para el proyecto si pueden ser eliminadas.
Se contará con la descarga de un Excel con la información de los archivos del proyecto/servicio dentro del repositorio e información inicial del mismo.
Se contará con un botón dentro de la lista de servicio/ proyectos que permitirá el cierre, con un mensaje de confirmación. | Observaciones:
Se ingresará desde la opción “Repositorio Documental” en el Home. Pueden ingresar los usuarios, Gestor del Portal y el Administrador Total.
Dentro del módulo de acuerdo con el tipo de usuario se le mostrará sus proyectos asignados, en caso de ser Administrador Total se le mostrará todos los registros.
Solo se puede navegar por proyecto asignado escogido
Se puede filtrar por tipo de proyecto.
Se cuenta con un buscador para ubicar el proyecto/servicio dentro de la relación según asignación.
Se puede subir archivos en cualquier de los 2 niveles del árbol del proyecto. Las extensiones para los archivos permitidos son: pdf, txt, doc, docx, xlsx, xlsm ,xls, pptx,  jpg,png,gif,bmp,mp4,avi,mov,flv, zip, rar, tar, gz
Se puede agregar nuevas carpetas al árbol documentario en cualquiera de los 2 niveles.
El Reporte en Excel solo se visualizará al escoger un proyecto
El añadir carpeta solo se visualizará al escoger un proyecto/servicio
Se puede descargar solo archivo por archivo de cada carpeta mas no todo lo que contiene una carpeta
Se puede eliminar archivos mas no carpetas que sean por defecto, las carpetas agregadas solo para el proyecto si pueden ser eliminadas.
Se contará con la descarga de un Excel con la información de los archivos del proyecto/servicio dentro del repositorio e información inicial del mismo.
Se contará con un botón dentro de la lista de servicio/ proyectos que permitirá el cierre, con un mensaje de confirmación. |

| Interfaz: | Interfaz: |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El usuario presiona el botón “Repositorio Documental” en la interfaz “Home”. | La Aplicación redireccionará a la interfaz “Repositorio Documental”. |

| El usuario presiona en el botón “Volver” | La Aplicación automáticamente se redirigirá a la interfaz “Home” |

| El usuario escoge el tipo de proyecto asignado | La galería de proyectos asignados solo mostrará los que coincidan con el tipo escogido. |

| El usuario presiona en el botón de un proyecto asignado | La Aplicación mostrará una galería con el nombre de las carpetas de Nivel 1 del proyecto escogido |

| El usuario presione el botón Excel tras escoger un proyecto | La aplicación abrirá un modal para seleccionar una ubicación del equipo donde descargará el reporte con todos los documentos y datos. |

| El usuario presiona en uno de los botones de las carpetas de Nivel 1 del proyecto escogido a gestionar | La Aplicación mostrará el contenido de esta carpeta de Nivel 1 en una grilla nueva |

| El usuario presiona en uno de los botones de las carpetas de Nivel 2 del proyecto escogido a gestionar | La Aplicación mostrará el contenido de esta carpeta de Nivel 2 en una grilla nueva |

| El usuario presione el botón “+” tras escoger un proyecto | La Aplicación abre modal “Crear Carpeta” |

| El usuario presione el botón “Agregar Carpeta” en el modal “Crear Carpeta” | La Aplicación agregará una nueva carpeta con el nombre indicado en el Nivel del proyecto en el que se encuentre. |

| El usuario presione el botón “X” en el modal “Crear Carpeta” | La Aplicación ocultará el modal “Crear Carpeta” limpiando sus campos. |

| El usuario presione el botón cargar archivo | La aplicación abrirá un modal para seleccionar un archivo del equipo y cargarlo en la carpeta en donde se encuentre |

| El usuario presione el botón “Eliminar” de un archivo | La Aplicación eliminará el archivo, previa confirmación de un modal. |

| Controles (Campos, Botones, etc.): | Controles (Campos, Botones, etc.): |

| Botón “Repositorio Documental”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Repositorio Documental”.
Visible: Siempre.
Botón “Volver”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Home”.
Visible: Siempre.
Botón “Tipo de Proyecto”
Formato: “Cuadro Combinado”
Acción: Filtrar los proyectos de acuerdo al tipo escogido de la lista.
Visible: Siempre
Lista de Proyectos
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Siempre
Botón de Proyecto a escoger
Formato: “Botón”
Acción: Visualizar carpetas de Nivel 1 del proyecto.
Visible: siempre.
Lista de Carpetas Nivel 1
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Escogido el proyecto.
Botón de Carpeta Nivel 1
Formato: “Botón”
Acción: Visualizar contenido de carpeta escogida en grilla “Nivel 1”.
Visible: Escogido el proyecto.
Lista de Carpetas Nivel 2
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Escogido carpeta Nivel 1.
Botón de Carpeta Nivel 2
Formato: “Botón”
Acción: Visualizar contenido de carpeta escogida en grilla “Nivel 2”.
Visible: Escogido el proyecto.
Lista de Contenido de carpeta Nivel 2
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Escogido la carpeta Nivel 2.
Botón “+”
Formato: “Botón”
Acción: Abre modal “Crear Carpeta” para crear la carpeta en el Nivel que se encuentre.
Visible: Escogido el proyecto.
Nombre Carpeta
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Modal “Crear Carpeta”.
Botón “X”
Formato: “Botón”
Acción: Oculta el modal “Crear Carpeta” limpiando sus campos.
Visible: Modal “Crear Carpeta”. 
Botón “Cargar archivo”
Formato: “Botón”
Acción: Abre un modal para cargar el archivo en el Nivel que se encuentre
Visible: Escogido el proyecto
Botón “Eliminar”
Formato: “Botón”
Acción: Elimina el archivo.
Visible: Cada archivo del proyecto 
Botón Excel
Formato: “Botón”
Acción: Descarga el reporte del proyecto
Visible: Escogido el proyecto. | Botón “Repositorio Documental”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Repositorio Documental”.
Visible: Siempre.
Botón “Volver”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Home”.
Visible: Siempre.
Botón “Tipo de Proyecto”
Formato: “Cuadro Combinado”
Acción: Filtrar los proyectos de acuerdo al tipo escogido de la lista.
Visible: Siempre
Lista de Proyectos
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Siempre
Botón de Proyecto a escoger
Formato: “Botón”
Acción: Visualizar carpetas de Nivel 1 del proyecto.
Visible: siempre.
Lista de Carpetas Nivel 1
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Escogido el proyecto.
Botón de Carpeta Nivel 1
Formato: “Botón”
Acción: Visualizar contenido de carpeta escogida en grilla “Nivel 1”.
Visible: Escogido el proyecto.
Lista de Carpetas Nivel 2
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Escogido carpeta Nivel 1.
Botón de Carpeta Nivel 2
Formato: “Botón”
Acción: Visualizar contenido de carpeta escogida en grilla “Nivel 2”.
Visible: Escogido el proyecto.
Lista de Contenido de carpeta Nivel 2
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Escogido la carpeta Nivel 2.
Botón “+”
Formato: “Botón”
Acción: Abre modal “Crear Carpeta” para crear la carpeta en el Nivel que se encuentre.
Visible: Escogido el proyecto.
Nombre Carpeta
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Modal “Crear Carpeta”.
Botón “X”
Formato: “Botón”
Acción: Oculta el modal “Crear Carpeta” limpiando sus campos.
Visible: Modal “Crear Carpeta”. 
Botón “Cargar archivo”
Formato: “Botón”
Acción: Abre un modal para cargar el archivo en el Nivel que se encuentre
Visible: Escogido el proyecto
Botón “Eliminar”
Formato: “Botón”
Acción: Elimina el archivo.
Visible: Cada archivo del proyecto 
Botón Excel
Formato: “Botón”
Acción: Descarga el reporte del proyecto
Visible: Escogido el proyecto. |



HU-010 – Administración de plantillas



<!-- Tabla 14 convertida a formato Markdown. -->

| ADMINISTRACIÓN DE PLANTILLAS | ADMINISTRACIÓN DE PLANTILLAS |

| --- | --- |

| Numero:
HU-010 | Usuario:
Gestor del Portal y Administrador Total |

| Nombre de la Historia:
Administración de árboles documentarios | Nombre de la Historia:
Administración de árboles documentarios |

| Descripción: 
Como Gestor del Portal deseo poder visualizar una interfaz donde pueda administrar las plantillas de los árboles documentarios. | Descripción: 
Como Gestor del Portal deseo poder visualizar una interfaz donde pueda administrar las plantillas de los árboles documentarios. |

| Observaciones:
Se ingresará desde la opción “Mantenimiento de plantillas” en el Home. Solo pueden ingresar el Gestor del portal y Administrador total. 
Dentro del módulo se contará con dos opciones: Relación de plantillas e Historial de plantillas.
Dentro de la sección de “Relación de plantillas” se encontrarán todas las plantillas clasificadas por tipo. Solo se podrá activar una plantilla por cada tipo.
Dentro de la sección de “Historial de plantillas” se podrá cargar nuevas plantillas indicando el tipo al que pertenecen.
Dentro de la sección de “Historial de plantillas” se podrá eliminar o descargar las plantillas que se desee. | Observaciones:
Se ingresará desde la opción “Mantenimiento de plantillas” en el Home. Solo pueden ingresar el Gestor del portal y Administrador total. 
Dentro del módulo se contará con dos opciones: Relación de plantillas e Historial de plantillas.
Dentro de la sección de “Relación de plantillas” se encontrarán todas las plantillas clasificadas por tipo. Solo se podrá activar una plantilla por cada tipo.
Dentro de la sección de “Historial de plantillas” se podrá cargar nuevas plantillas indicando el tipo al que pertenecen.
Dentro de la sección de “Historial de plantillas” se podrá eliminar o descargar las plantillas que se desee. |

| Interfaz:

 


Pantalla Relación de Plantillas
  
Pantalla Historial de Plantillas
 
Pantalla Subir Archivo | Interfaz:

 


Pantalla Relación de Plantillas
  
Pantalla Historial de Plantillas
 
Pantalla Subir Archivo |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El usuario presiona el botón “Mantenimiento de plantillas” en la interfaz “Home”. | La Aplicación redireccionará a la interfaz “Mantenimiento de Plantillas”. |

| El usuario presiona en el botón “Volver” | La Aplicación automáticamente se redirigirá a la interfaz “Home” |

| El usuario presione Visitar en la sección de “Relación de plantillas activas” o “Historial de plantillas” | La Aplicación ingresará a la sección correspondiente |

| El usuario ingrese sección de “Relación de plantillas” | La Aplicación mostrará una vista donde se encuentras las plantillas clasificadas por tipo |

| El usuario de clic en una de las plantillas por cada tipo  
Sección: Relación de plantillas | La Aplicación solo debe permitir seleccionar una opción por cada tipo de plantilla |

| El usuario ingrese a la sección de “Historial de plantillas” | La Aplicación mostrará toda la lista de las plantillas cargadas. |

| El usuario presione el botón cargar archivo
Sección: Historial de plantillas | La aplicación abrirá un modal para seleccionar un archivo del equipo y un desplegable para seleccionar el tipo del archivo (servicio, proyecto o reventa) |

| El usuario presione el botón “X”
Sección: Historial de plantillas | La Aplicación eliminará la plantilla cargada, previa confirmación de un modal. |

| Controles (Campos, Botones, etc.): | Controles (Campos, Botones, etc.): |

| Botón “Mantenimiento de plantillas”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Mantenimiento de Plantillas”.
Visible: Para el Gestor del Portal y Administrador Total.
Botón “Volver”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Home”.
Visible: Siempre.
Botón “relación de Plantillas activas”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Relación de plantillas activas”.
Visible: Siempre
Botón “Historial de plantillas”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Historial de plantillas”.
Visible: Siempre
Botón “Cargar archivo”
Formato: “botón”
Acción: Abre un modal para cargar el archivo clasificándolo por tipo
Visible: Siempre
Tipo 
Formato: “desplegable”
Acción: Seleccionas el tipo de documento que se está cargando: Servicio, proyecto o Reventa.
Visible: Siempre
Botón “X”
Formato: “botón”
Acción: Elimina la plantilla.
Visible: Siempre. 
Botón “Descargar”
Formato: “botón”
Acción: Descarga la plantilla histórica
Visible: Siempre.
Botón “Guardar”
Formato: “botón”
Acción: guarda los cambios realizados
Visible: Siempre.
Botón “Cancelar”
Formato: “botón”
Acción: No guarda los cambios realizados y regresa a la vista anterior.
Visible: Siempre. | Botón “Mantenimiento de plantillas”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Mantenimiento de Plantillas”.
Visible: Para el Gestor del Portal y Administrador Total.
Botón “Volver”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Home”.
Visible: Siempre.
Botón “relación de Plantillas activas”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Relación de plantillas activas”.
Visible: Siempre
Botón “Historial de plantillas”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Historial de plantillas”.
Visible: Siempre
Botón “Cargar archivo”
Formato: “botón”
Acción: Abre un modal para cargar el archivo clasificándolo por tipo
Visible: Siempre
Tipo 
Formato: “desplegable”
Acción: Seleccionas el tipo de documento que se está cargando: Servicio, proyecto o Reventa.
Visible: Siempre
Botón “X”
Formato: “botón”
Acción: Elimina la plantilla.
Visible: Siempre. 
Botón “Descargar”
Formato: “botón”
Acción: Descarga la plantilla histórica
Visible: Siempre.
Botón “Guardar”
Formato: “botón”
Acción: guarda los cambios realizados
Visible: Siempre.
Botón “Cancelar”
Formato: “botón”
Acción: No guarda los cambios realizados y regresa a la vista anterior.
Visible: Siempre. |



HU-011 – Notificación de creación de nuevo Registro en Borrador por Sales Specialist



<!-- Tabla 15 convertida a formato Markdown. -->

| Notificación DE CREACIÓN DE NUEVO REGISTRO EN BORRADOR | Notificación DE CREACIÓN DE NUEVO REGISTRO EN BORRADOR |

| --- | --- |

| Numero:
HU-011 | Usuario:
Sales Specialist |

| Nombre de la Historia:
Notificación de creación de nuevo Registro en Borrador | Nombre de la Historia:
Notificación de creación de nuevo Registro en Borrador |

| Descripción: 
Como usuario deseo que la aplicación envíe un correo por creación de registro | Descripción: 
Como usuario deseo que la aplicación envíe un correo por creación de registro |

| Observaciones:
Será enviado a las personas que creo el registro 
Tendrá un enlace directo al registro para su visualización. | Observaciones:
Será enviado a las personas que creo el registro 
Tendrá un enlace directo al registro para su visualización. |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El creador del registro recibe e ingresa en el correo | Le aparezca la notificación con enlace al registro para visualizarlo. |



HU-012 – Notificación de recordatorio de nuevo Registro en Borrador



<!-- Tabla 16 convertida a formato Markdown. -->

| NotifIFICACION DE RECORDATORIO DE REGISTRO EN BORRADOR | NotifIFICACION DE RECORDATORIO DE REGISTRO EN BORRADOR |

| --- | --- |

| Numero:
HU-012 | Usuario:
Sales Specialist |

| Nombre de la Historia:
Notificación de recordatorio de nuevo Registro en Borrador | Nombre de la Historia:
Notificación de recordatorio de nuevo Registro en Borrador |

| Descripción: 
Como usuario deseo que la aplicación envíe un correo de recordatorio por cada registro que se encuentre en estado “En Borrador” | Descripción: 
Como usuario deseo que la aplicación envíe un correo de recordatorio por cada registro que se encuentre en estado “En Borrador” |

| Observaciones:
Será enviado a la persona que creo el registro.
Será enviado una vez a la semana los días Lunes a las 9:00 am
Tendrá un enlace directo al registro para su visualización. | Observaciones:
Será enviado a la persona que creo el registro.
Será enviado una vez a la semana los días Lunes a las 9:00 am
Tendrá un enlace directo al registro para su visualización. |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El creador del registro recibe e ingresa en el correo | Le aparezca la notificación con enlace al registro para visualizarlo. |



HU-013 – Notificación de envío a Aprobación de nuevo Registro por Sales Specialist



<!-- Tabla 17 convertida a formato Markdown. -->

| Notificación DE NUEVO REGISTRO A CUSTOMER | Notificación DE NUEVO REGISTRO A CUSTOMER |

| --- | --- |

| Numero:
HU-013 | Usuario:
Sales Specialist, Customer Support |

| Nombre de la Historia:
Notificación de creación de nuevo Registro | Nombre de la Historia:
Notificación de creación de nuevo Registro |

| Descripción: 
Como usuario deseo que la aplicación envíe un correo al aprobador Customer Support una vez registrado un nuevo servicio | Descripción: 
Como usuario deseo que la aplicación envíe un correo al aprobador Customer Support una vez registrado un nuevo servicio |

| Observaciones:
Será enviado a las personas con el rol de Customer Support.
Se copiará al sales specialist
Tendrá un enlace directo al registro para su visualización. | Observaciones:
Será enviado a las personas con el rol de Customer Support.
Se copiará al sales specialist
Tendrá un enlace directo al registro para su visualización. |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El (Los) representante(s) con rol Customer Support recibe(n) e ingresa(n) en el correo | Le aparezca la notificación con enlace al registro para visualizarlo, verificando a la vez su cambio de estado a “En revisión”. |





HU-014 – Notificación de aprobación del Customer Support hacia el Controller



<!-- Tabla 18 convertida a formato Markdown. -->

|  |  |

| --- | --- |

| Numero:
HU-014 | Usuario:
Controller / Sales specialist / Customer support |

| Nombre de la Historia:
Notificación de aprobación hacia el controller | Nombre de la Historia:
Notificación de aprobación hacia el controller |

| Descripción: 
Como usuario deseo que la aplicación envíe un correo al Controller una vez que el Customer Support apruebe el registro. | Descripción: 
Como usuario deseo que la aplicación envíe un correo al Controller una vez que el Customer Support apruebe el registro. |

| Observaciones:
Será enviado a la(s) persona(s) con rol Controller 
Se copiará al Sales specialist y Customer support
Tendrá un enlace directo al registro para su visualización. | Observaciones:
Será enviado a la(s) persona(s) con rol Controller 
Se copiará al Sales specialist y Customer support
Tendrá un enlace directo al registro para su visualización. |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| Es aprobado el registro | El (Los) representante(s) con rol Controller recibe(n) e ingresa(n) en el correo conteniendo la aprobación indicada y un enlace al registro para visualizarlo, verificando a la vez su cambio de estado a “Aprobado”. |



HU-015- Notificación de aprobación por Controller hacia los interesados.



<!-- Tabla 19 convertida a formato Markdown. -->

|  |  |

| --- | --- |

| Numero:
HU-015 | Usuario:
Controller, Customer Support, Sales specialist, Gestor del portal y Usuarios registrados. |

| Nombre de la Historia:
Notificación de aprobación de controller | Nombre de la Historia:
Notificación de aprobación de controller |

| Descripción: 
Como usuario deseo que la aplicación envíe un correo al Controller , sales specialist, Customer Support, Gestor del Portal y Usuarios registrados; una vez que el Controller apruebe el registro. | Descripción: 
Como usuario deseo que la aplicación envíe un correo al Controller , sales specialist, Customer Support, Gestor del Portal y Usuarios registrados; una vez que el Controller apruebe el registro. |

| Observaciones:
Será enviado a la(s) persona(s) con rol Controller, Sales specialist, Customer Support, Gestor del portal y Usuarios registrados cuando se apruebe. Detallando que el registro se encuentra aprobado y pueden cargar los archivos dentro del módulo documental
Tendrá un enlace directo al registro para su visualización. | Observaciones:
Será enviado a la(s) persona(s) con rol Controller, Sales specialist, Customer Support, Gestor del portal y Usuarios registrados cuando se apruebe. Detallando que el registro se encuentra aprobado y pueden cargar los archivos dentro del módulo documental
Tendrá un enlace directo al registro para su visualización. |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| Es aprobado el registro | El (Los) representante(s) con rol Controller, Customer Support, Sales specialist, Gestor del Portal y usuarios recibe(n) e ingresa(n) en el correo conteniendo la aprobación indicada y un enlace al registro para visualizarlo, verificando a la vez su cambio de estado a “Aprobado”. |





HU-016– Notificación de Rechazo por Customer Support o Controller



<!-- Tabla 20 convertida a formato Markdown. -->

|  |  |

| --- | --- |

| Numero:
HU-016 | Usuario:
Controller, Costumer Support, Sales specialist |

| Nombre de la Historia:
Notificación de Rechazo de Customer Support o controller | Nombre de la Historia:
Notificación de Rechazo de Customer Support o controller |

| Descripción: 
Como usuario deseo que la aplicación envíe un correo a las personas correspondientes cuando el Customer Support o controller realice un rechazo de un registro. | Descripción: 
Como usuario deseo que la aplicación envíe un correo a las personas correspondientes cuando el Customer Support o controller realice un rechazo de un registro. |

| Observaciones:
Si es rechazado por el Customer Support se enviará el correo al Sales specialist con copia al Customer support.
Si es rechazado por el Controller, se enviará el correo al Sales specialist y Customer support con copia al Controller.
Tendrá un enlace directo al registro para su visualización. | Observaciones:
Si es rechazado por el Customer Support se enviará el correo al Sales specialist con copia al Customer support.
Si es rechazado por el Controller, se enviará el correo al Sales specialist y Customer support con copia al Controller.
Tendrá un enlace directo al registro para su visualización. |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| Es observado el registro por Customer support | El Sales Specialist creador recibe el correo conteniendo la observación indicada y un enlace al registro para visualizarlo, verificando a la vez su cambio de estado a “En Observación”. En copia del correo se encontrará el Customer support |

| Es observado el registro por Controller | El Sales Specialist y Customer support recibe el correo conteniendo la observación indicada y un enlace al registro para visualizarlo, verificando a la vez su cambio de estado a “En Observación”. En copia del correo se encontrará el Controller. |



HU-017– Notificación de recordatorio de Aprobación



<!-- Tabla 21 convertida a formato Markdown. -->

| NotifIFICACION DE RECORDATORIO DE APROBACIÓN | NotifIFICACION DE RECORDATORIO DE APROBACIÓN |

| --- | --- |

| Numero:
HU-017 | Usuario:
Customer support / Controller |

| Nombre de la Historia:
Notificación de recordatorio de aprobación | Nombre de la Historia:
Notificación de recordatorio de aprobación |

| Descripción: 
Como usuario deseo que la aplicación envíe un correo de recordatorio diario por cada registro que falta aprobación | Descripción: 
Como usuario deseo que la aplicación envíe un correo de recordatorio diario por cada registro que falta aprobación |

| Observaciones:
Será enviado a la persona que le corresponda aprobar (Customer support / Controller)
Será enviado una vez al dia a las 9:00 am
Tendrá un enlace directo al registro para su visualización. | Observaciones:
Será enviado a la persona que le corresponda aprobar (Customer support / Controller)
Será enviado una vez al dia a las 9:00 am
Tendrá un enlace directo al registro para su visualización. |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El Controller o Customer ingresan al buzón de correo. | Le aparezca la notificación con enlace al registro para visualizarlo. |





HU-018- Notificación de proyecto cerrado



<!-- Tabla 22 convertida a formato Markdown. -->

| Notificación | Notificación |

| --- | --- |

| Numero:
HU-017 | Usuario:
Customer Support / Sales specialist / Controller/ Usuarios / Gestor de Portal |

| Nombre de la Historia:
Notificación de proyecto cerrado | Nombre de la Historia:
Notificación de proyecto cerrado |

| Descripción: 
Como usuario deseo que la aplicación envíe un correo a las personas correspondientes cuando el proyecto sea cerrado | Descripción: 
Como usuario deseo que la aplicación envíe un correo a las personas correspondientes cuando el proyecto sea cerrado |

| Observaciones:
Será enviado a la(s) persona(s) involucradas en el proyecto. Sales Specialist-Sales Support, Customer Support, Controller, Gestor del portal y todos los usuarios registrados para cargar documento
Tendrá un enlace directo a la visualización. | Observaciones:
Será enviado a la(s) persona(s) involucradas en el proyecto. Sales Specialist-Sales Support, Customer Support, Controller, Gestor del portal y todos los usuarios registrados para cargar documento
Tendrá un enlace directo a la visualización. |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| Es cerrado el registro | Las personas involucradas en el proyecto recibirán el correo conteniendo el cerrado del proyecto indicado y un enlace al registro para visualizarlo, verificando a la vez su cambio de estado a “Cerrado”. |



HU-019 – Notificación al cancelar un registro



<!-- Tabla 23 convertida a formato Markdown. -->

|  |  |

| --- | --- |

| Numero:
HU-019 | Usuario:
Customer Support, Sales Specialist |

| Nombre de la Historia:
Notificación de cambios en registro de proyecto cerrado | Nombre de la Historia:
Notificación de cambios en registro de proyecto cerrado |

| Descripción: 
Como usuario deseo que la aplicación envíe un correo a las personas correspondientes cuando el proyecto tenga algún cambio en el registro cerrado | Descripción: 
Como usuario deseo que la aplicación envíe un correo a las personas correspondientes cuando el proyecto tenga algún cambio en el registro cerrado |

| Observaciones:
Será enviado a la(s) persona(s) involucradas en el proyecto.
Tendrá un enlace directo a la visualización. | Observaciones:
Será enviado a la(s) persona(s) involucradas en el proyecto.
Tendrá un enlace directo a la visualización. |

| Criterios de Aceptación: | Criterios de Aceptación: |

| Cuando | Espero |

| El usuario decide cancelar un registro | Las personas involucradas en el proyecto recibirán el correo con un enlace al registro para visualizarlo. Verificando a la vez su cambio de estado a “Cancelado”. |

| El Customer Support o Administradores decide cancelar un registro | Las personas involucradas en el proyecto recibirán el correo con un enlace al registro para visualizarlo. Verificando a la vez su cambio de estado a “Servicio/proyecto cancelado”. |







HU-020 – Modulo de Administración



<!-- Tabla 24 convertida a formato Markdown. -->

|  |  | Numero:
HU-020 |

| --- | --- | --- |

| Usuario:
Administrador Total | Nombre de la Historia:
Módulo de Administración | Nombre de la Historia:
Módulo de Administración |

| Descripción: 
Como usuario deseo poder tener una interfaz de visualización para gestionar las listas que interactúan con el aplicativo. | Descripción: 
Como usuario deseo poder tener una interfaz de visualización para gestionar las listas que interactúan con el aplicativo. | Observaciones:
Solo la persona con rol de Administrador Total puede ingresar.
Los roles de usuario no son gestionables.
Dentro de Accesos a Usuario se puede agregar o quitar usuarios por cada tipo de rol.
Dentro de Tipo de Moneda, se puede agregar, modificar o quitar las opciones de tipo de moneda para los registros.
Dentro de Service Category, se puede se puede agregar, modificar o quitar las opciones para los registros.
Dentro de Cliente, se puede se puede agregar, modificar o quitar la lista de clientes disponibles para los registros.
Para la agregación o modificación de cualquier lista los campos a mostrar son obligatorios. |

| Observaciones:
Solo la persona con rol de Administrador Total puede ingresar.
Los roles de usuario no son gestionables.
Dentro de Accesos a Usuario se puede agregar o quitar usuarios por cada tipo de rol.
Dentro de Tipo de Moneda, se puede agregar, modificar o quitar las opciones de tipo de moneda para los registros.
Dentro de Service Category, se puede se puede agregar, modificar o quitar las opciones para los registros.
Dentro de Cliente, se puede se puede agregar, modificar o quitar la lista de clientes disponibles para los registros.
Para la agregación o modificación de cualquier lista los campos a mostrar son obligatorios. | Interfaz:
Bandeja de Administración – Sección Acceso a Usuarios:



Bandeja de Administración – Sección Acceso a Usuarios – Nuevo Usuario:

Bandeja de Administración – Sección Acceso a Usuarios – Actualizar Usuario:

Bandeja de Administración – Sección Tipo de Moneda:


Bandeja de Administración – Sección Tipo de Moneda – Agregar Moneda:

Bandeja de Administración – Sección Tipo de Moneda – Actualizar Moneda:

Bandeja de Administración – Sección Service Category:


Bandeja de Administración – Sección Service Category – Nuevo Service Category:

Bandeja de Administración – Sección Service Category – Actualizar Service Category:

Bandeja de Administración – Sección Clientes:


Bandeja de Administración – Sección Clientes – Nuevo Cliente:

Bandeja de Administración – Sección Clientes – Actualizar Cliente: | Interfaz:
Bandeja de Administración – Sección Acceso a Usuarios:



Bandeja de Administración – Sección Acceso a Usuarios – Nuevo Usuario:

Bandeja de Administración – Sección Acceso a Usuarios – Actualizar Usuario:

Bandeja de Administración – Sección Tipo de Moneda:


Bandeja de Administración – Sección Tipo de Moneda – Agregar Moneda:

Bandeja de Administración – Sección Tipo de Moneda – Actualizar Moneda:

Bandeja de Administración – Sección Service Category:


Bandeja de Administración – Sección Service Category – Nuevo Service Category:

Bandeja de Administración – Sección Service Category – Actualizar Service Category:

Bandeja de Administración – Sección Clientes:


Bandeja de Administración – Sección Clientes – Nuevo Cliente:

Bandeja de Administración – Sección Clientes – Actualizar Cliente: |

| Interfaz:
Bandeja de Administración – Sección Acceso a Usuarios:



Bandeja de Administración – Sección Acceso a Usuarios – Nuevo Usuario:

Bandeja de Administración – Sección Acceso a Usuarios – Actualizar Usuario:

Bandeja de Administración – Sección Tipo de Moneda:


Bandeja de Administración – Sección Tipo de Moneda – Agregar Moneda:

Bandeja de Administración – Sección Tipo de Moneda – Actualizar Moneda:

Bandeja de Administración – Sección Service Category:


Bandeja de Administración – Sección Service Category – Nuevo Service Category:

Bandeja de Administración – Sección Service Category – Actualizar Service Category:

Bandeja de Administración – Sección Clientes:


Bandeja de Administración – Sección Clientes – Nuevo Cliente:

Bandeja de Administración – Sección Clientes – Actualizar Cliente: | Criterios de Aceptación: | Criterios de Aceptación: |

| Criterios de Aceptación: | Cuando | Cuando |

| Espero | El usuario presiona el botón “Administración” en la interfaz “Home”. | El usuario presiona el botón “Administración” en la interfaz “Home”. |

| La Aplicación redireccionará a la interfaz “Administración”. | El usuario presiona en el botón “Volver” | El usuario presiona en el botón “Volver” |

| La Aplicación automáticamente se redirigirá a la interfaz “Home” | El usuario presione el botón “Accesos a Usuarios” en la sección de “Accesos a Usuarios” | El usuario presione el botón “Accesos a Usuarios” en la sección de “Accesos a Usuarios” |

| La Aplicación ingresará a la sección para la gestión de Usuarios | El usuario presione en “Nuevo Usuario” de la sección “Accesos a Usuarios” | El usuario presione en “Nuevo Usuario” de la sección “Accesos a Usuarios” |

| La Aplicación mostrará una ventana emergente “Agregar Usuario” donde se podrá agregar un usuario | El usuario presione en “Crear Nuevo Usuario” de la ventana emergente “Agregar Usuario” 
Sección: Accesos a Usuarios | El usuario presione en “Crear Nuevo Usuario” de la ventana emergente “Agregar Usuario” 
Sección: Accesos a Usuarios |

| La Aplicación ocultará la ventana emergente “Agregar Usuario” y se creará un nuevo usuario, en caso de no agregar todos los campos indicará este suceso con un mensaje de error y no ocultará la ventana emergente “Agregar Usuario” | El usuario presione en el botón “X” de la ventana emergente “Agregar Usuario” 
Sección: Accesos a Usuarios | El usuario presione en el botón “X” de la ventana emergente “Agregar Usuario” 
Sección: Accesos a Usuarios |

| La Aplicación ocultará la ventana emergente “Agregar Usuario” y a su vez limpiará sus campos. | El usuario presione en el botón “Editar” de cualquier usuario registrado de la sección “Accesos a Usuarios” | El usuario presione en el botón “Editar” de cualquier usuario registrado de la sección “Accesos a Usuarios” |

| La Aplicación mostrará una ventana emergente “Modificar Usuario” donde se podrá modificar el usuario correspondiente. | El usuario presione en “Actualizar Usuario” de la ventana emergente “Modificar Usuario” 
Sección: Accesos a Usuarios | El usuario presione en “Actualizar Usuario” de la ventana emergente “Modificar Usuario” 
Sección: Accesos a Usuarios |

| La Aplicación ocultará la ventana emergente “Modificar Usuario” y se actualizará al usuario, en caso de no agregar todos los campos indicará este suceso con un mensaje de error y no ocultará la ventana emergente “Modificar Usuario” | El usuario presione en el botón “X” de la ventana emergente “Modificar Usuario” 
Sección: Accesos a Usuarios | El usuario presione en el botón “X” de la ventana emergente “Modificar Usuario” 
Sección: Accesos a Usuarios |

| La Aplicación ocultará la ventana emergente “Modificar Usuario” y a su vez limpiará sus campos. | El usuario presione el botón “Tipo de Moneda” en la sección de “Tipo de Moneda” | El usuario presione el botón “Tipo de Moneda” en la sección de “Tipo de Moneda” |

| La Aplicación ingresará a la sección para la gestión de Monedas | El usuario presione en “Nueva Moneda” de la sección “Tipo de Moneda” | El usuario presione en “Nueva Moneda” de la sección “Tipo de Moneda” |

| La Aplicación mostrará una ventana emergente “Agregar Moneda” donde se podrá agregar una moneda | El usuario presione en “Crear Nueva Moneda” de la ventana emergente “Agregar Moneda” 
Sección: Tipo de Moneda | El usuario presione en “Crear Nueva Moneda” de la ventana emergente “Agregar Moneda” 
Sección: Tipo de Moneda |

| La Aplicación ocultará la ventana emergente “Agregar Moneda” y se creará una nueva moneda, en caso de no agregar todos los campos indicará este suceso con un mensaje de error y no ocultará la ventana emergente “Agregar Moneda” | El usuario presione en el botón “X” de la ventana emergente “Agregar Moneda” 
Sección: Tipo de Moneda | El usuario presione en el botón “X” de la ventana emergente “Agregar Moneda” 
Sección: Tipo de Moneda |

| La Aplicación ocultará la ventana emergente “Agregar Moneda” y a su vez limpiará sus campos. | El usuario presione en el botón “Editar” de cualquier moneda registrada de la sección “Tipo de Moneda” | El usuario presione en el botón “Editar” de cualquier moneda registrada de la sección “Tipo de Moneda” |

| La Aplicación mostrará una ventana emergente “Modificar Moneda” donde se podrá modificar el usuario correspondiente. | El usuario presione en “Actualizar Moneda” de la ventana emergente “Modificar Moneda” 
Sección: Tipo de Moneda | El usuario presione en “Actualizar Moneda” de la ventana emergente “Modificar Moneda” 
Sección: Tipo de Moneda |

| La Aplicación ocultará la ventana emergente “Modificar Moneda” y se actualizará la moneda, en caso de no agregar todos los campos indicará este suceso con un mensaje de error y no ocultará la ventana emergente “Modificar Moneda” | El usuario presione en el botón “X” de la ventana emergente “Modificar Moneda” 
Sección: Tipo de Moneda | El usuario presione en el botón “X” de la ventana emergente “Modificar Moneda” 
Sección: Tipo de Moneda |

| La Aplicación ocultará la ventana emergente “Modificar Moneda” y a su vez limpiará sus campos. | El usuario presione el botón “Service Category” en la sección de “Service Category” | El usuario presione el botón “Service Category” en la sección de “Service Category” |

| La Aplicación ingresará a la sección para la gestión de Service Category | El usuario presione en “Nuevo Service Category” de la sección “Tipo de Service Category” | El usuario presione en “Nuevo Service Category” de la sección “Tipo de Service Category” |

| La Aplicación mostrará una ventana emergente “Agregar Service Category” donde se podrá agregar un Service Category | El usuario presione en “Crear Nuevo Service Category” de la ventana emergente “Agregar Service Category” 
Sección: Service Category | El usuario presione en “Crear Nuevo Service Category” de la ventana emergente “Agregar Service Category” 
Sección: Service Category |

| La Aplicación ocultará la ventana emergente “Agregar Service Category” y se creará un nuevo Service Category, en caso de no agregar todos los campos indicará este suceso con un mensaje de error y no ocultará la ventana emergente “Agregar Service Category” | El usuario presione en el botón “X” de la ventana emergente “Agregar Service Category” 
Sección: Service Category | El usuario presione en el botón “X” de la ventana emergente “Agregar Service Category” 
Sección: Service Category |

| La Aplicación ocultará la ventana emergente “Agregar Service Category” y a su vez limpiará sus campos. | El usuario presione en el botón “Editar” de cualquier Service Category registrado de la sección “Service Category” | El usuario presione en el botón “Editar” de cualquier Service Category registrado de la sección “Service Category” |

| La Aplicación mostrará una ventana emergente “Modificar Service Category” donde se podrá modificar el usuario correspondiente. | El usuario presione en “Actualizar Moneda” de la ventana emergente “Modificar Service Category” 
Sección: Service Category | El usuario presione en “Actualizar Moneda” de la ventana emergente “Modificar Service Category” 
Sección: Service Category |

| La Aplicación ocultará la ventana emergente “Modificar Service Category” y se actualizará la moneda, en caso de no agregar todos los campos indicará este suceso con un mensaje de error y no ocultará la ventana emergente “Modificar Service Category” | El usuario presione en el botón “X” de la ventana emergente “Modificar Moneda” 
Sección: Service Category | El usuario presione en el botón “X” de la ventana emergente “Modificar Moneda” 
Sección: Service Category |

| La Aplicación ocultará la ventana emergente “Modificar Service Category” y a su vez limpiará sus campos. | El usuario presione el botón “Clientes” en la sección de “Clientes” | El usuario presione el botón “Clientes” en la sección de “Clientes” |

| La Aplicación ingresará a la sección para la gestión de Clientes | El usuario presione en “Nuevo Cliente” de la sección “Clientes” | El usuario presione en “Nuevo Cliente” de la sección “Clientes” |

| La Aplicación mostrará una ventana emergente “Agregar Cliente” donde se podrá agregar un Cliente | El usuario presione en “Crear Nuevo Cliente” de la ventana emergente “Agregar Cliente” 
Sección: Clientes | El usuario presione en “Crear Nuevo Cliente” de la ventana emergente “Agregar Cliente” 
Sección: Clientes |

| La Aplicación ocultará la ventana emergente “Agregar Cliente” y se creará un nuevo Cliente, en caso de no agregar todos los campos indicará este suceso con un mensaje de error y no ocultará la ventana emergente “Agregar Cliente” | El usuario presione en el botón “X” de la ventana emergente “Agregar Cliente” 
Sección: Clientes | El usuario presione en el botón “X” de la ventana emergente “Agregar Cliente” 
Sección: Clientes |

| La Aplicación ocultará la ventana emergente “Agregar Cliente” y a su vez limpiará sus campos. | El usuario presione en el botón “Editar” de cualquier Cliente registrado de la sección “Clientes” | El usuario presione en el botón “Editar” de cualquier Cliente registrado de la sección “Clientes” |

| La Aplicación mostrará una ventana emergente “Modificar Cliente” donde se podrá modificar el usuario correspondiente. | El usuario presione en “Actualizar Cliente” de la ventana emergente “Modificar Cliente” 
Sección: Clientes | El usuario presione en “Actualizar Cliente” de la ventana emergente “Modificar Cliente” 
Sección: Clientes |

| La Aplicación ocultará la ventana emergente “Modificar Cliente” y se actualizará el cliente, en caso de no agregar todos los campos indicará este suceso con un mensaje de error y no ocultará la ventana emergente “Modificar Cliente” | El usuario presione en el botón “X” de la ventana emergente “Modificar Cliente” 
Sección: Clientes | El usuario presione en el botón “X” de la ventana emergente “Modificar Cliente” 
Sección: Clientes |

| La Aplicación ocultará la ventana emergente “Modificar Cliente” y a su vez limpiará sus campos. | Controles (Campos, Botones, etc.): | Controles (Campos, Botones, etc.): |

| Controles (Campos, Botones, etc.): | Botón “Administración”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Administración”.
Visible: Para el Administrador Total.
Nombre Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Correo Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Rol Usuario
Formato: “Label”
Tipo de dato: Texto.
 No Editable
Visible: Siempre
Botón “Accesos a Usuarios”
Formato: “Botón”
Acción: Redireccionar a la sección para la gestión de Usuarios.
Visible: Siempre.
Botón “Nuevo Usuario”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Agregar Usuario” donde se podrá agregar un usuario.
Visible: Sección Accesos a Usuarios
Nombre Usuario
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Usuario"
Rol Usuario
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de rol
Editable
Visible: Ventana Emergente “Agregar Usuario"
Botón “Crear Nuevo Usuario”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Usuario” y crear un nuevo usuario, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Agregar Usuario"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Usuario” y limpiar sus campos
Visible: Ventana Emergente “Agregar Usuario"
Botón “Editar Usuario”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Editar Usuario” donde se podrá editar un usuario.
Visible: Siempre en cada usuario registrado
Nombre Usuario
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Usuario"
Rol Usuario
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de rol
Editable
Visible: Ventana Emergente “Editar Usuario"
Condición
Formato: Switch
Acción: Selecciona si se activa o no usuario
Editable
Visible: Ventana Emergente “Editar Usuario"
Botón “Actualizar Usuario”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Usuario” y actualizar el usuario, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Editar Usuario"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Usuario” y limpiar sus campos
Visible: Ventana Emergente “Editar Usuario"
Lista de Usuarios
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Sección Accesos a Usuarios
Botón “Tipo de Moneda”
Formato: “Botón”
Acción: Redireccionar a la sección para la gestión de monedas.
Visible: Siempre.
Botón “Nueva Moneda”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Agregar Moneda” donde se podrá agregar una moneda.
Visible: Sección Tipo de Moneda
Nombre Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Moneda"
Nomenclatura Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Moneda"
Tipo Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Moneda"
Botón “Crear Nueva Moneda”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Moneda” y crear una nueva moneda, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Agregar Moneda "
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Moneda” y limpiar sus campos
Visible: Ventana Emergente “Agregar Moneda "
Botón “Editar Moneda”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Editar Moneda” donde se podrá editar una moneda.
Visible: Siempre en cada moneda registrada
Nombre Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Moneda"
Nomenclatura Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Moneda"
Tipo Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Moneda"
Condición
Formato: Switch
Acción: Selecciona si se activa o no moneda
Editable
Visible: Ventana Emergente “Editar Moneda "
Botón “Actualizar Moneda”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Moneda” y actualizar la moneda, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Editar Moneda"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Moneda” y limpiar sus campos
Visible: Ventana Emergente “Editar Moneda"
Lista de Monedas
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Sección Tipo de Moneda
Botón “Service Category”
Formato: “Botón”
Acción: Redireccionar a la sección para la gestión de Service Category.
Visible: Siempre.
Botón “Nuevo Service Category”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Agregar Service Category” donde se podrá agregar un Service Category.
Visible: Sección Service Category
Nombre Service Category
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Service Category "
Botón “Crear Nuevo Service Category”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Service Category” y crear un nuevo Service Category, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Agregar Service Category"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Service Category” y limpiar sus campos
Visible: Ventana Emergente “Agregar Service Category"
Botón “Editar Service Category”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Editar Service Category” donde se podrá editar un Service Category.
Visible: Siempre en cada Service Category registrado
Nombre Service Category
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Service Category "
Condición
Formato: Switch
Acción: Selecciona si se activa o no Service Category
Editable
Visible: Ventana Emergente “Editar Service Category"
Botón “Actualizar Service Category”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Service Category” y actualizar el Service Category, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Editar Service Category "
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Service Category” y limpiar sus campos
Visible: Ventana Emergente “Editar Service Category "
Lista de Service Category
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Sección Tipo de Moneda
Botón “Clientes”
Formato: “Botón”
Acción: Redireccionar a la sección para la gestión de clientes.
Visible: Siempre.
Botón “Nuevo Cliente”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Agregar Cliente” donde se podrá agregar un cliente.
Visible: Sección Clientes
Nombre Cliente
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Cliente"
Botón “Crear Nuevo Cliente”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Cliente” y crear un nuevo cliente, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Agregar Cliente"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Cliente” y limpiar sus campos
Visible: Ventana Emergente “Agregar Cliente"
Botón “Editar Cliente”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Editar Cliente” donde se podrá editar un cliente.
Visible: Siempre en cada cliente registrado
Nombre Cliente
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Cliente"
Condición
Formato: Switch
Acción: Selecciona si se activa o no cliente
Editable
Visible: Ventana Emergente “Editar Cliente"
Botón “Actualizar Cliente”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Cliente” y actualizar el cliente, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Editar Cliente"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Cliente” y limpiar sus campos
Visible: Ventana Emergente “Editar Cliente"
Lista de Clientes
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Sección Clientes | Botón “Administración”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Administración”.
Visible: Para el Administrador Total.
Nombre Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Correo Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Rol Usuario
Formato: “Label”
Tipo de dato: Texto.
 No Editable
Visible: Siempre
Botón “Accesos a Usuarios”
Formato: “Botón”
Acción: Redireccionar a la sección para la gestión de Usuarios.
Visible: Siempre.
Botón “Nuevo Usuario”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Agregar Usuario” donde se podrá agregar un usuario.
Visible: Sección Accesos a Usuarios
Nombre Usuario
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Usuario"
Rol Usuario
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de rol
Editable
Visible: Ventana Emergente “Agregar Usuario"
Botón “Crear Nuevo Usuario”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Usuario” y crear un nuevo usuario, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Agregar Usuario"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Usuario” y limpiar sus campos
Visible: Ventana Emergente “Agregar Usuario"
Botón “Editar Usuario”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Editar Usuario” donde se podrá editar un usuario.
Visible: Siempre en cada usuario registrado
Nombre Usuario
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Usuario"
Rol Usuario
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de rol
Editable
Visible: Ventana Emergente “Editar Usuario"
Condición
Formato: Switch
Acción: Selecciona si se activa o no usuario
Editable
Visible: Ventana Emergente “Editar Usuario"
Botón “Actualizar Usuario”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Usuario” y actualizar el usuario, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Editar Usuario"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Usuario” y limpiar sus campos
Visible: Ventana Emergente “Editar Usuario"
Lista de Usuarios
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Sección Accesos a Usuarios
Botón “Tipo de Moneda”
Formato: “Botón”
Acción: Redireccionar a la sección para la gestión de monedas.
Visible: Siempre.
Botón “Nueva Moneda”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Agregar Moneda” donde se podrá agregar una moneda.
Visible: Sección Tipo de Moneda
Nombre Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Moneda"
Nomenclatura Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Moneda"
Tipo Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Moneda"
Botón “Crear Nueva Moneda”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Moneda” y crear una nueva moneda, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Agregar Moneda "
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Moneda” y limpiar sus campos
Visible: Ventana Emergente “Agregar Moneda "
Botón “Editar Moneda”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Editar Moneda” donde se podrá editar una moneda.
Visible: Siempre en cada moneda registrada
Nombre Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Moneda"
Nomenclatura Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Moneda"
Tipo Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Moneda"
Condición
Formato: Switch
Acción: Selecciona si se activa o no moneda
Editable
Visible: Ventana Emergente “Editar Moneda "
Botón “Actualizar Moneda”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Moneda” y actualizar la moneda, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Editar Moneda"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Moneda” y limpiar sus campos
Visible: Ventana Emergente “Editar Moneda"
Lista de Monedas
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Sección Tipo de Moneda
Botón “Service Category”
Formato: “Botón”
Acción: Redireccionar a la sección para la gestión de Service Category.
Visible: Siempre.
Botón “Nuevo Service Category”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Agregar Service Category” donde se podrá agregar un Service Category.
Visible: Sección Service Category
Nombre Service Category
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Service Category "
Botón “Crear Nuevo Service Category”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Service Category” y crear un nuevo Service Category, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Agregar Service Category"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Service Category” y limpiar sus campos
Visible: Ventana Emergente “Agregar Service Category"
Botón “Editar Service Category”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Editar Service Category” donde se podrá editar un Service Category.
Visible: Siempre en cada Service Category registrado
Nombre Service Category
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Service Category "
Condición
Formato: Switch
Acción: Selecciona si se activa o no Service Category
Editable
Visible: Ventana Emergente “Editar Service Category"
Botón “Actualizar Service Category”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Service Category” y actualizar el Service Category, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Editar Service Category "
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Service Category” y limpiar sus campos
Visible: Ventana Emergente “Editar Service Category "
Lista de Service Category
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Sección Tipo de Moneda
Botón “Clientes”
Formato: “Botón”
Acción: Redireccionar a la sección para la gestión de clientes.
Visible: Siempre.
Botón “Nuevo Cliente”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Agregar Cliente” donde se podrá agregar un cliente.
Visible: Sección Clientes
Nombre Cliente
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Cliente"
Botón “Crear Nuevo Cliente”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Cliente” y crear un nuevo cliente, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Agregar Cliente"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Cliente” y limpiar sus campos
Visible: Ventana Emergente “Agregar Cliente"
Botón “Editar Cliente”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Editar Cliente” donde se podrá editar un cliente.
Visible: Siempre en cada cliente registrado
Nombre Cliente
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Cliente"
Condición
Formato: Switch
Acción: Selecciona si se activa o no cliente
Editable
Visible: Ventana Emergente “Editar Cliente"
Botón “Actualizar Cliente”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Cliente” y actualizar el cliente, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Editar Cliente"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Cliente” y limpiar sus campos
Visible: Ventana Emergente “Editar Cliente"
Lista de Clientes
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Sección Clientes |

| Botón “Administración”
Formato: “Botón”
Acción: Redireccionar a la interfaz “Administración”.
Visible: Para el Administrador Total.
Nombre Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Correo Usuario
Formato: “Label”
Tipo de dato: Texto.
No Editable
Visible: Siempre.
Rol Usuario
Formato: “Label”
Tipo de dato: Texto.
 No Editable
Visible: Siempre
Botón “Accesos a Usuarios”
Formato: “Botón”
Acción: Redireccionar a la sección para la gestión de Usuarios.
Visible: Siempre.
Botón “Nuevo Usuario”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Agregar Usuario” donde se podrá agregar un usuario.
Visible: Sección Accesos a Usuarios
Nombre Usuario
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Usuario"
Rol Usuario
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de rol
Editable
Visible: Ventana Emergente “Agregar Usuario"
Botón “Crear Nuevo Usuario”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Usuario” y crear un nuevo usuario, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Agregar Usuario"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Usuario” y limpiar sus campos
Visible: Ventana Emergente “Agregar Usuario"
Botón “Editar Usuario”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Editar Usuario” donde se podrá editar un usuario.
Visible: Siempre en cada usuario registrado
Nombre Usuario
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Usuario"
Rol Usuario
Formato: “Cuadro Combinado”
Acción: Selecciona de la lista el tipo de rol
Editable
Visible: Ventana Emergente “Editar Usuario"
Condición
Formato: Switch
Acción: Selecciona si se activa o no usuario
Editable
Visible: Ventana Emergente “Editar Usuario"
Botón “Actualizar Usuario”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Usuario” y actualizar el usuario, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Editar Usuario"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Usuario” y limpiar sus campos
Visible: Ventana Emergente “Editar Usuario"
Lista de Usuarios
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Sección Accesos a Usuarios
Botón “Tipo de Moneda”
Formato: “Botón”
Acción: Redireccionar a la sección para la gestión de monedas.
Visible: Siempre.
Botón “Nueva Moneda”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Agregar Moneda” donde se podrá agregar una moneda.
Visible: Sección Tipo de Moneda
Nombre Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Moneda"
Nomenclatura Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Moneda"
Tipo Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Moneda"
Botón “Crear Nueva Moneda”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Moneda” y crear una nueva moneda, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Agregar Moneda "
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Moneda” y limpiar sus campos
Visible: Ventana Emergente “Agregar Moneda "
Botón “Editar Moneda”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Editar Moneda” donde se podrá editar una moneda.
Visible: Siempre en cada moneda registrada
Nombre Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Moneda"
Nomenclatura Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Moneda"
Tipo Moneda
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Moneda"
Condición
Formato: Switch
Acción: Selecciona si se activa o no moneda
Editable
Visible: Ventana Emergente “Editar Moneda "
Botón “Actualizar Moneda”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Moneda” y actualizar la moneda, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Editar Moneda"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Moneda” y limpiar sus campos
Visible: Ventana Emergente “Editar Moneda"
Lista de Monedas
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Sección Tipo de Moneda
Botón “Service Category”
Formato: “Botón”
Acción: Redireccionar a la sección para la gestión de Service Category.
Visible: Siempre.
Botón “Nuevo Service Category”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Agregar Service Category” donde se podrá agregar un Service Category.
Visible: Sección Service Category
Nombre Service Category
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Service Category "
Botón “Crear Nuevo Service Category”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Service Category” y crear un nuevo Service Category, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Agregar Service Category"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Service Category” y limpiar sus campos
Visible: Ventana Emergente “Agregar Service Category"
Botón “Editar Service Category”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Editar Service Category” donde se podrá editar un Service Category.
Visible: Siempre en cada Service Category registrado
Nombre Service Category
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Service Category "
Condición
Formato: Switch
Acción: Selecciona si se activa o no Service Category
Editable
Visible: Ventana Emergente “Editar Service Category"
Botón “Actualizar Service Category”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Service Category” y actualizar el Service Category, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Editar Service Category "
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Service Category” y limpiar sus campos
Visible: Ventana Emergente “Editar Service Category "
Lista de Service Category
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Sección Tipo de Moneda
Botón “Clientes”
Formato: “Botón”
Acción: Redireccionar a la sección para la gestión de clientes.
Visible: Siempre.
Botón “Nuevo Cliente”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Agregar Cliente” donde se podrá agregar un cliente.
Visible: Sección Clientes
Nombre Cliente
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Agregar Cliente"
Botón “Crear Nuevo Cliente”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Cliente” y crear un nuevo cliente, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Agregar Cliente"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Agregar Cliente” y limpiar sus campos
Visible: Ventana Emergente “Agregar Cliente"
Botón “Editar Cliente”
Formato: “Botón”
Acción: Mostrar una ventana emergente “Editar Cliente” donde se podrá editar un cliente.
Visible: Siempre en cada cliente registrado
Nombre Cliente
Formato: “Input”
Tipo de dato: Texto.
Editable
Visible: Ventana Emergente “Editar Cliente"
Condición
Formato: Switch
Acción: Selecciona si se activa o no cliente
Editable
Visible: Ventana Emergente “Editar Cliente"
Botón “Actualizar Cliente”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Cliente” y actualizar el cliente, en caso de no agregar todos los campos mostrar un mensaje de error.
Visible: Ventana Emergente “Editar Cliente"
Botón “X”
Formato: “Botón”
Acción: Ocultar la ventana emergente “Editar Cliente” y limpiar sus campos
Visible: Ventana Emergente “Editar Cliente"
Lista de Clientes
Formato: “Galería”
Tipo de dato: Texto.
No Editable
Visible: Sección Clientes |  |  |

|  |  |  |



Glosario de Iconos



En esta sección, se explica detalladamente los iconos usados en los prototipos de la Aplicación de Gestor Documental . Cada icono representa una acción:





<!-- Tabla 25 convertida a formato Markdown. -->

| Icono | DESCRIPCIÓN |

| --- | --- |

|  | Ver |

|  | Aprobar/Rechazar |

|  | Subir Documento |

|  | Adjuntar Archivos |

|  | Descargar documento |





Arquitectura



En esta sección, se explica detalladamente la arquitectura para el aplicativo Gestor Documental



**[Imagen 7]** Descripción de imagen: recurso incrustado | tamaño aprox: 631x460px.



Descripción de la tecnología a usar: 



> Microsoft Power Apps 

- Lienzo de la solución que permite la implementación de la aplicación.

- Cada usuario deberá acceder a la aplicación desde su PC / Tablet y deberá identificarse con su cuenta de Office 365.

- La información será registrada en Sharepoint



> Microsoft Power Automate: 

- Flujo automatizado para envío de notificaciones a los usuarios de la aplicación. 



> Microsoft SharePoint 

- Contenedor de registros y origen de base de datos de la aplicación.
