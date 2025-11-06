# MANUAL ADMINISTRADOR

**- APP Document Control Manager -**
**V1.0**
**Preparado para:** ABB
**Preparado Por:** Alexander Paisig

*Winner – Microsoft Partner – 2022 Partner of the Year – Perú*
*Winner – Microsoft Partner – 2022 Partner of the Year – Perú*

---

## ÍNDICE

I REVISIONES – 3
 1.1 Registro de cambios – 3
 1.2 Revisores – 3

II INTRODUCCIÓN – 4
 2.1 Objetivo del Documento – 4
 2.2 Ingreso a la aplicación – 4

III ACCESOS ÁRBOL DOCUMENTARIO – 5
 3.1 Autenticación con cuenta de O365 – 5
 3.2 Lista de Registros SharePoint – 5
 3.3 Biblioteca de Árbol Documentario – 10

IV ACCESOS ÁRBOL DOCUMENTARIO – 16
 4.1 Autenticación con cuenta de O365 – 16
 4.1 Inicio de Aplicación – 16
 4.2 Home principal de la aplicación – 17
 4.3 Módulo Mantenimiento Plantillas – 18
 4.4 Módulo Relación de Plantillas – 18
 4.5 Módulo Relación de Plantillas – 22

V MODULO ADMINISTRACIÓN – 29
 5.1 Autenticación con cuenta de O365 – 29
 5.2 Inicio de Aplicación – 29
 5.3 Home principal de la aplicación – 30
 5.4 Módulo Accesos a Usuarios y Roles – 31
 5.5 Nuevos Usuarios (Creación) – 31
 5.6 Nuevos Usuarios (Edición) – 33
 5.7 Roles (Edición) – 34
 5.8 Tipo de Moneda – 36
 5.9 Tipo de Moneda (Nueva Moneda) – 36
 5.10 Tipo Moneda (Edición) – 38
 5.11 Service Category – 39
 5.12 Service Category (Nuevo Service Category) – 40
 5.13 Service Category (Edición) – 42
 5.14 Clientes – 43
 5.15 Clientes (Nuevo Cliente) – 45
 5.16 Clientes (Edición) – 47

---

## REVISIONES

### Registro de cambios

| Fecha      | Autor            | Versión | Referencia de cambios  |
| ---------- | ---------------- | :-----: | ---------------------- |
| 12/11/2024 | Alexander Paisig |   1.0   | Creación del documento |

### Revisores

| Nombre          | Versión | Posición         | Fecha      |
| --------------- | :-----: | ---------------- | ---------- |
| Lady Chuquizuta |   1.0   | Jefe de proyecto | 13/11/2024 |

---

## INTRODUCCIÓN

APP DOCUMENT CONTROL MANAGER, es una solución completa con integración de Office 365. Esta solución abarca la creación, seguimiento y aprobación de registros para generar finalmente un árbol documentario y envío de reporte con todo el contenido del árbol.

### Objetivo del Documento

El objetivo del presente documento es presentar y guiar paso a paso la funcionalidad de la aplicación APP DOCUMENT CONTROL MANAGER, el cual permite el registro de interacción, visualización, aprobación, creación de árbol documentario y envío de reporte.

Este documento está dirigido para los administradores, con la intención de agilizar el aprendizaje y asegurar el uso correcto del sistema.

### Ingreso a la aplicación

**Enlace de aplicación**
App Document Control Manager

**Enlaces de SharePoint**
Lista Registros
Biblioteca Árbol Documentario

---

## ACCESOS ÁRBOL DOCUMENTARIO

### 3.1 Autenticación con cuenta de O365

Abrir el enlace del ambiente respectivo en el navegador (se recomienda Google Chrome). Se mostrará la siguiente pantalla.
*[Descripción de imagen: Pantalla de inicio de sesión de Microsoft 365 mostrando campos “Correo electrónico, teléfono o Skype” y botón “Siguiente”; branding corporativo en el encabezado.]*

Luego ingresamos nuestras credenciales y clic en “”.
*[Descripción de imagen: Diálogo de autenticación O365 solicitando contraseña, con botón “Iniciar sesión”.]*

### 3.2 Lista de Registros SharePoint

Pantalla inicial de carga de Lista de SharePoint.
*[Descripción de imagen: Vista de lista moderna de SharePoint con columnas como “Nro_OPP”, “Usuarios”, “Título”, “Modificado”. Barra de búsqueda y controles de vista/filtrado arriba.]*

Ingresar a **Lista Registros** y ubicar la columna **Nro_OPP**.

Clic en la columna y seleccionar “**Filter by**”.
*[Descripción de imagen: Menú contextual de columna de SharePoint con opciones: Sort ascending/descending, Filter by, Column settings.]*

Se abrirá un panel en la parte derecha.
*[Descripción de imagen: Panel de filtrado de SharePoint a la derecha con cuadro de búsqueda para valores de la columna y lista de valores de “Nro_OPP”. Botones “Apply” y “Clear”.]*

Seleccionar el “**Nro_OPP**” o ingresarlo y clic en el botón “**Apply**”.

Luego, se filtrará por el “Nro_OPP” seleccionado, ir hacia la columna “**Usuarios**” y seleccionar haciendo clic en la parte izquierda en el “**ID**” del registro.
*[Descripción de imagen: Fila resaltada con ID seleccionado en el borde izquierdo.]*

Clic en el ícono lápiz “**Edit**”, se abrirá un cuadro con todos los registros.
*[Descripción de imagen: Panel de edición de ítem en SharePoint con campos del registro; icono de lápiz en la barra de comandos.]*

Dirigirse hacia “**Usuarios**” y agregar a los usuarios nuevos en “**Enter a name or email address**”.
*[Descripción de imagen: Control de People Picker de SharePoint mostrando sugerencias al escribir.]*

Como ejemplo, se tomará al usuario “**Ar-Developer**”.

Hacer clic en **Save** una vez agregado.

### 3.3 Biblioteca de Árbol Documentario

Pantalla inicial de carga de Lista de SharePoint.
*[Descripción de imagen: Vista de biblioteca de documentos de SharePoint con carpetas y columnas “Nombre”, “Modificado”, “Modificado por”.]*

Ingresar a **Biblioteca Árbol Documentario** y ubicar la carpeta con el número de “**Nro_OPP**”.

Hacer clic en los 3 puntos de la carpeta con el “Nro_OPP” y dirigirse hacia “**Manage access**”.
*[Descripción de imagen: Menú “...” (More options) de una carpeta en SharePoint con opción “Manage access”.]*

Se mostrará la siguiente pantalla con los usuarios que tienen acceso hacia esa carpeta.
*[Descripción de imagen: Panel “Manage access” listando usuarios/grupos con nivel de acceso (Read/Edit/Full Control) y botón “Grant access”.]*

Clic en el ícono
*[Descripción de imagen: Ícono “+” o “Add people” dentro del panel de permisos.]*

Luego de ello, se mostrará la siguiente pantalla y se deberá ingresar al usuario que anteriormente se agregó a la Lista de Registros (Punto 3.2).
*[Descripción de imagen: Cuadro para agregar personas con campo de texto y opciones de nivel de permiso.]*

Como ejemplo anterior, tomaremos al usuario “**AR-Developer**” y seleccionar.

Quitar el check de “**Notify people**”.

Clic en “**Grant access**”.

Aparecerá la ventana con la confirmación de que se agregó.
*[Descripción de imagen: Notificación de SharePoint confirmando que se otorgó acceso.]*

Clic en “**X**” para cerrar o cerrar la página.

**Nota:** Estas acciones es exclusivo para usuarios con rol **Full Control**.

---

## ACCESOS ÁRBOL DOCUMENTARIO

### 4.1 Autenticación con cuenta de O365

Abrir el enlace del ambiente respectivo en el navegador (se recomienda Google Chrome). Se mostrará la siguiente pantalla.
*[Descripción de imagen: Pantalla de inicio de sesión de O365 como en 3.1.]*

Luego ingresamos nuestras credenciales y clic en “”.
*[Descripción de imagen: Paso de contraseña y confirmación de inicio de sesión.]*

### 4.1 Inicio de Aplicación

Pantalla inicial de carga de la aplicación.
*[Descripción de imagen: Splash o pantalla de carga con logotipo/título de “APP Document Control Manager”.]*

### 4.2 Home principal de la aplicación

A continuación, se muestra los módulos disponibles habilitados para el usuario “**Administrador Total**”.

* **Nuevo Registro**
* **Bandeja de Registros**
* **Repositorio Documental**
* **Mantenimiento Plantillas**
* **Administración**

Seleccionar el módulo “**Mantenimiento Plantillas**” haciendo clic en “**Visitar**” del módulo.
*[Descripción de imagen: Tarjetas de módulos con botón “Visitar”.]*

### 4.3 Módulo Mantenimiento Plantillas

A continuación, se muestra los siguientes módulos:

* **Relación de Plantillas**
* **Historial de Plantillas**
  *[Descripción de imagen: Dos tarjetas/botones para navegar a cada submódulo.]*

### 4.4 Módulo Relación de Plantillas

Seleccionar el módulo “**Relación de Plantillas**” haciendo clic en “**Visitar**” del módulo.
*[Descripción de imagen: Tarjeta “Relación de Plantillas” con botón “Visitar”.]*

Se mostrará la siguiente pantalla.
*[Descripción de imagen: Matriz/listado de tipos de plantillas con opciones de selección (checkbox/radio) por tipo.]*

Los valores seleccionados para cada tipo de plantillas son los que generará el árbol documentario cuando se apruebe un registro.

Para guardar una plantilla de cualquier tipo con la estructura correcta, se tiene que seleccionar la plantilla que elija y clic en el botón “**Guardar**” (Se habilita el botón).
*[Descripción de imagen: Botón “Guardar” habilitándose tras seleccionar opciones.]*

Se mostrará la confirmación de las plantillas y clic en el botón “**Guardar Plantillas**”.
*[Descripción de imagen: Diálogo de confirmación con botones “Guardar Plantillas” / “Cancelar”.]*

Se mostrará un mensaje de carga.
*[Descripción de imagen: Indicador de progreso/spinner.]*

Se regresará a la pantalla anterior con la confirmación del cambio en las plantillas seleccionadas.

Validar ingresando de nuevo al módulo.
*[Descripción de imagen: Vista actualizada con los valores persistidos.]*

### 4.5 Módulo Relación de Plantillas

Seleccionar el módulo “**Historial de Plantillas**” haciendo clic en “**Visitar**” del módulo.
*[Descripción de imagen: Tarjeta “Historial de Plantillas” con botón “Visitar”.]*

Se mostrará la siguiente pantalla, indicando las plantillas activas.
*[Descripción de imagen: Tabla con filas de plantillas, columnas: Tipo, Fecha, Activo, etc.]*

Clic en el botón “**Subir Archivo**”.

Se tiene que seleccionar el “**Tipo**” y **adjuntar** el archivo **Excel** que servirá como plantilla.

**Nota:** El archivo Excel debe tener la información consolidada en una **tabla** llamado **“ARBOL_NIVELADO”**.
*[Descripción de imagen: Modal con campo “Tipo” (dropdown) y selector de archivo; leyenda con el requisito de la tabla ARBOL_NIVELADO.]*

Una vez adjuntado el documento y seleccionado el tipo de plantilla, hacer clic en el botón “**Subir Nueva Plantilla**”.

Se mostrará la validación cargando.
*[Descripción de imagen: Barra/rueda de progreso indicando subida y validación.]*

En caso tenga **caracteres especiales**, **no se considerará** el documento y no se cargará.

**Nota:** La columna “**Carpeta**” **no debe** contener los siguientes caracteres (`" " # % * : < > ? / |`).
*[Descripción de imagen: Mensaje de error resaltando caracteres no permitidos.]*

En caso tenga la estructura correcta, se cargará de manera satisfactoria y se mostrará de la siguiente manera.
*[Descripción de imagen: Fila de plantilla “Activa” con metadatos y marca de validación OK.]*

Se valida que la plantilla ha sido subida.
*[Descripción de imagen: Notificación tipo toast “Plantilla subida correctamente”.]*

---

## MODULO ADMINISTRACIÓN

### 5.1 Autenticación con cuenta de O365

Abrir el enlace del ambiente respectivo en el navegador (se recomienda Google Chrome). Se mostrará la siguiente pantalla.
*[Descripción de imagen: Pantalla de inicio de sesión O365.]*

Luego ingresamos nuestras credenciales y clic en “”.
*[Descripción de imagen: Paso de contraseña/confirmación.]*

### 5.2 Inicio de Aplicación

Pantalla inicial de carga de la aplicación.
*[Descripción de imagen: Splash/cargando de la app.]*

### 5.3 Home principal de la aplicación

A continuación, se muestra los módulos disponibles habilitados para el usuario “**Administrador Total**”.

* **Nuevo Registro**
* **Bandeja de Registros**
* **Repositorio Documental**
* **Mantenimiento Plantillas**
* **Administración**

Seleccionar el módulo “**Administración**” haciendo clic en “**Visitar**” del módulo.
*[Descripción de imagen: Mosaico de módulos con “Administración” destacado.]*

### 5.4 Módulo Accesos a Usuarios y Roles

De inicio se muestra el submódulo “**Accesos a Usuarios y Roles**”.

Y opciones para selección, seleccionar “**Usuarios**”:
*[Descripción de imagen: Pestañas “Usuarios” / “Roles”; tabla de usuarios con columnas Nombre, Rol, Condición, Acciones.]*

### 5.5 Nuevos Usuarios (Creación)

Para crear nuevos usuarios se tiene que hacer clic en “**Nuevo Usuario**“.
*[Descripción de imagen: Botón “+ Nuevo Usuario”.]*

Buscar al usuario, indicar el **rol**, la **condición** y clic en el botón “**Crear Nuevo Usuario**”.
*[Descripción de imagen: Modal con campo buscador (people picker), dropdown de “Rol Usuario”, selector de “Condición” (Activo/Inactivo), botón “Crear Nuevo Usuario”.]*

Debe quedar de la siguiente manera como ejemplo:
*[Descripción de imagen: Registro nuevo en la tabla con datos completos y estado “Activo”.]*

Se mostrará al usuario nuevo cargado:
*[Descripción de imagen: Fila visible en primer lugar con confirmación visual.]*

### 5.6 Nuevos Usuarios (Edición)

Para editar el rol de un usuario, se debe hacer clic en el ícono “**Lápiz**”.
*[Descripción de imagen: Ícono de lápiz en la columna Acciones.]*

Seleccionar el “**Rol Usuario**”, la “**Condición**” y clic en el botón “**Editar Usuario**” para guardar la información del usuario seleccionado.
*[Descripción de imagen: Panel de edición con controles y botón “Editar Usuario”.]*

### 5.7 Roles (Edición)

Seleccionar la opción de “**Roles**”.
*[Descripción de imagen: Cambio de pestaña a “Roles”. Lista de roles con nombre, descripción, condición, acciones.]*

Clic en el ícono “**Lápiz**” para editar el rol.
*[Descripción de imagen: Modal de edición de rol con campo “Condición”.]*

Seleccionar la “**Condición**” y clic en el botón “**Editar Rol**” para guardar la información del usuario seleccionado.
*[Descripción de imagen: Confirmación visual de guardado.]*

### 5.8 Tipo de Moneda

Seleccionar el ítem “**Tipo de Moneda**” dentro de las opciones en la parte superior.
*[Descripción de imagen: Navegación superior con pestaña “Tipo de Moneda”; tabla de monedas (Código, Símbolo, Descripción, Estado).]*

### 5.9 Tipo de Moneda (Nueva Moneda)

Clic en el ícono “**+ Nueva Moneda**”.
*[Descripción de imagen: Botón “+ Nueva Moneda”.]*

Ingresar toda la información que se requiere, **todos los campos son obligatorios**.
*[Descripción de imagen: Formulario con campos Código, Nombre, Símbolo, País/Región, Estado.]*

Una vez llenado toda la información solicitante, clic en “**Nuevo Moneda**”.

### 5.10 Tipo Moneda (Edición)

Seleccionar el ícono “**Lápiz**” del registro a editar.
*[Descripción de imagen: Modal con los campos precargados para edición.]*

Ingresar todos los campos correspondientes y clic en “**Editar Moneda**”.

Se visualiza la moneda editada correctamente.
*[Descripción de imagen: Mensaje/etiqueta de éxito y fila actualizada.]*

### 5.11 Service Category

Seleccionar el ítem “**Service Category**” dentro de las opciones en la parte superior.
*[Descripción de imagen: Pestaña “Service Category” con tabla de categorías (Código, Nombre, Descripción, Estado).]*

### 5.12 Service Category (Nuevo Service Category)

Clic en el ícono “**+ Nuevo Service Category**”.
*[Descripción de imagen: Botón para crear nueva categoría de servicio.]*

Ingresar toda la información que se requiere, **todos los campos son obligatorios**.
*[Descripción de imagen: Formulario con campos de la categoría y validaciones.]*

Una vez llenado toda la información solicitante, clic en “**Nuevo Service Category**”.

Se visualiza el registro creado.
*[Descripción de imagen: Fila recién creada en la tabla, resaltada.]*

### 5.13 Service Category (Edición)

Seleccionar el ícono “**Lápiz**” del registro a editar.
*[Descripción de imagen: Modal de edición de categoría.]*

Ingresar todos los campos correspondientes y clic en “**Editar Service Category**”.

Se visualiza el **Service Category** editado correctamente.
*[Descripción de imagen: Alerta de éxito/confirmación.]*

### 5.14 Clientes

Seleccionar el ítem “**Clientes**” dentro de las opciones en la parte superior.
*[Descripción de imagen: Pestaña “Clientes” con tabla (Nombre, Documento, País, Estado, Acciones).]*

Adicional a ello, hay un **campo buscador** para buscar a los clientes de acuerdo con lo que se ingrese:
*[Descripción de imagen: Cuadro de búsqueda con resultados filtrados en la tabla.]*

### 5.15 Clientes (Nuevo Cliente)

Clic en el ícono “**+ Nuevo Cliente**”.
*[Descripción de imagen: Botón para crear cliente.]*

Ingresar toda la información que se requiere, **todos los campos son obligatorios**.
*[Descripción de imagen: Formulario con datos de cliente: Razón Social/Nombre, Nro. Documento, Dirección, Contacto, Estado.]*

Una vez llenado toda la información solicitante, clic en “**Nuevo Cliente**”.

Se visualiza el registro creado.
*[Descripción de imagen: Nueva fila con datos completos y estado activo.]*

### 5.16 Clientes (Edición)

Seleccionar el ícono “**Lápiz**” del registro a editar.
*[Descripción de imagen: Modal de edición de cliente.]*

Ingresar todos los campos correspondientes y clic en “**Editar Cliente**”.

Se visualiza el **Cliente** editado correctamente.
*[Descripción de imagen: Confirmación de guardado y fila actualizada.]*

---

**APP DOCUMENT CONTROL MANAGER                V1.0**

**APP DOCUMENT CONTROL MANAGER                V1.0**
