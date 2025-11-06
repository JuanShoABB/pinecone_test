# MANUAL DE USUARIO

**GESTOR DOCUMENTAL**
**V1.0**

**Preparado Por:** G&S
**Cliente:** ABB

---

*Winner – Microsoft Partner – 2022 Partner of the Year – Perú*

---

## ÍNDICE

**I REVISIONES**
1.1 Registro de cambios – 3
1.2 Revisores – 3

**II INTRODUCCIÓN**
2.1 Audiencia del documento – 4
2.2 Objetivo del documento – 4
2.3 Definiciones, abreviaciones y acrónimos – 4

**III Uso del Sistema**
3.1 Ingreso al Gestor Documental – 5
3.2 Nuevo Registro – 8
3.2.1 Ingresar datos - Draft – 8
3.2.2 Ingresar datos - Submit – 9
3.3 Bandeja de Registros – 11
3.3.1 Actualizar un Registro – 12
3.3.2 Repositorio Documental de un Registro – 15
3.3.3 Visualización de un Registro – 16
3.3.4 Visualización de Cambios en Registro – 17
3.3.5 Cancelar un Registro – 18
3.4 Aprobar Registro – Customer Support – 20
3.5 Aprobar Registro – Controller – 22
3.6 Observar Registro – Customer Support – 25
3.7 Observar Registro - Controller – 27
3.8 Repositorio Documental – 29
3.8.1 Visualizar Reporte del árbol documental – 29
3.8.2 Visualizar ruta en SharePoint – 30
3.8.3 Visualizar detalle del Servicio/Proyecto – 31
3.8.4 Cerrar un Servicio/Proyecto – 35

---

## REVISIONES

### Registro de cambios

| Fecha      | Autor         | Versión | Referencia de cambios  |
| ---------- | ------------- | :-----: | ---------------------- |
| 29/10/2024 | Sussan Minaya |   1.0   | Creación del documento |

### Revisores

| Nombre          | Versión | Posición         | Fecha      |
| --------------- | :-----: | ---------------- | ---------- |
| Lady Chuquizuta |   1.0   | Jefe de proyecto | 30/10/2024 |

---

## INTRODUCCIÓN

### Audiencia del documento

Este documento tiene como finalidad plasmar las funcionalidades del Sistema Gestor Documental.
Está dirigido a **Usuarios**, **Sales Specialist**, **Controller**, **Customer Support** y **Gestor Documental**.

### Objetivo del documento

El presente documento tiene como objetivo explicar las funcionalidades paso a paso de los diferentes módulos del Gestor Documental con ayuda de imágenes y ejemplos reales, en función a lo indicado en las reuniones con los usuarios líderes.

### Definiciones, abreviaciones y acrónimos

| Concepto | Descripción                                                    |
| -------- | -------------------------------------------------------------- |
| Interfaz | Medio por el cual el usuario puede interactuar con el sistema. |

---

## Uso del Sistema

### 3.1 Ingreso al Gestor Documental

Para acceder a la página principal del Gestor Documental ingresar a la siguiente ruta:

```
https://apps.powerapps.com/play/e/ad83e287-bb69-ee97-915c-a548c011be5c/a/7d2f8bf2-3987-4c05-b0f0-fe158bb9e91d?tenantId=372ee9e0-9ce0-4033-a64a-c07073a91ecd
```

Seguido iniciamos sesión con el correo corporativo y seleccionamos “Siguiente”.
*[Descripción de imagen: Pantalla de inicio de sesión de Microsoft PowerApps mostrando el campo de correo electrónico y botón “Siguiente”.]*

Luego ingresamos la contraseña y seleccionamos “Iniciar sesión”.
*[Descripción de imagen: Pantalla de autenticación O365 con campo “Contraseña” y botón “Iniciar sesión”.]*

A continuación, Office 365 validará si el correo es válido y nos redirigirá a la página principal (Home) del Gestor Documental.
*[Descripción de imagen: Pantalla principal de la aplicación con mosaico de módulos: Nuevo Registro, Bandeja de Registros, Repositorio Documental, Mantenimiento de Plantillas, Administración.]*

#### En el Home se presentan los siguientes módulos:

* **Nuevo registro:** Permite registrar el servicio/proyecto según la orden de compra y adjuntar documentos.
* **Bandeja de registros:** Presenta un listado de registros con búsqueda de servicios/proyectos.
* **Repositorio documental:** Muestra el listado con el árbol documental de cada servicio/proyecto.
* **Mantenimiento de plantillas:** Permite administrar plantillas (solo accesible para Administrador total).
* **Administración:** Permite gestionar usuarios, tipos de moneda, categorías y clientes (solo Administrador total).

---

**Tipos de archivos que pueden ser adjuntados en el sistema:**

| Tipo       | Extensión                      |
| ---------- | ------------------------------ |
| Word       | .doc / .docx / .docm           |
| Excel      | .xlsx / .xlsm / .xls           |
| PowerPoint | .ppt / .pptx                   |
| Outlook    | .msg                           |
| Notas      | .txt                           |
| Imagen     | .jpg / .png / .gif / .bmp      |
| Video      | .mp4 / .avi / .mov / .flv      |
| Compresor  | .zip / .rar / .tar / .gz / .7z |
| Acrobat    | .pdf                           |
| Autocad    | .dwg / .dxf                    |

---

### 3.2 Nuevo Registro

El usuario **Sales Specialist** selecciona el módulo “Nuevo registro” → “Visitar”.
El sistema muestra dos pestañas:

* Para guardar como **Draft** (solo algunos campos requeridos)
* Para iniciar flujo **Submit** (todos los campos + adjuntar archivos).

---

#### 3.2.1 Ingresar datos - Draft

El usuario completa algunos campos y selecciona el botón “Draft”.
*[Descripción de imagen: Formulario con campos de texto, desplegables y botón “Draft”.]*

El sistema actualiza y muestra un mensaje indicando “registro creado como borrador” con estado **En borrador**.
*[Descripción de imagen: Notificación emergente “El registro se creó en borrador correctamente”.]*

#### 3.2.2 Ingresar datos - Submit

El usuario completa todos los campos y adjunta documentos en la pestaña **Adjuntar Documentos**.
*[Descripción de imagen: Sección con listado de documentos y botón “Adjuntar”.]*

Luego selecciona “Submit”.
El sistema valida extensiones y limita el campo “Otros” a **máximo 6 documentos**.
*[Descripción de imagen: Ventana con mensaje “Registro creado con estado En revisión”.]*

---

### 3.3 Bandeja de Registros

El usuario ingresa al módulo “Bandeja de registros” → “Visitar”.
*[Descripción de imagen: Interfaz con filtros de búsqueda, tabla de registros y botones de acción (Editar, Ver, Cancelar, etc.).]*

Permite:

* Filtrar registros
* Buscar servicios/proyectos
* Exportar a Excel
* Actualizar listado

#### 3.3.1 Actualizar un Registro

Solo los registros con estado **En borrador** u **Observado** pueden actualizarse.
*[Descripción de imagen: Botón “Editar” al lado de cada registro.]*

El usuario edita los campos, adjunta documentos y selecciona “Submit”.
El sistema cambia el estado a **En revisión** y envía notificación por correo.

También puede guardar nuevamente como “Draft” si lo desea.

Para refrescar o exportar:

* **Actualizar** → recarga la lista.
* **Exportar a Excel** → descarga archivo con datos de registros.

#### 3.3.2 Repositorio Documental de un Registro

Seleccionar “Repositorio Documental”.
*[Descripción de imagen: Vista del árbol documental con carpetas del proyecto.]*

Se mostrarán carpetas por defecto.
(Ver detalles en el punto 3.8.)

#### 3.3.3 Visualización de un Registro

Seleccionar “Ver los detalles del elemento”.
*[Descripción de imagen: Ventana con pestañas “General”, “Documentos”, “Aprobaciones”.]*

El sistema muestra el detalle del registro en modo lectura.

#### 3.3.4 Visualización de Cambios en Registro

Seleccionar “Ver Log”.
*[Descripción de imagen: Ventana emergente con historial de cambios de estado: fecha, usuario, estado anterior/nuevo.]*

#### 3.3.5 Cancelar un Registro

Solo para estados **En borrador** o **En observación**.
Clic en “Cancelar Registro”.
*[Descripción de imagen: Modal con campo de comentario y botones “Sí / No”.]*

El sistema cambia estado a **Cancelado** y envía correo notificando la cancelación.

---

### 3.4 Aprobar Registro – Customer Support

El usuario **Customer Support** abre la Bandeja, selecciona el registro **En revisión** y presiona “Aprobar”.
*[Descripción de imagen: Ventana con campos “Nro. de orden de venta” + “Adjuntar archivo”.]*

El sistema cambia el estado a **Pre-Aprobado** y notifica por correo al Controller.

---

### 3.5 Aprobar Registro – Controller

El **Controller** abre el registro **Pre-Aprobado**, revisa la pestaña “Aprobación” y selecciona “Aprobar”.
*[Descripción de imagen: Modal de confirmación “¿Desea aprobar el registro?” con botón “Sí”.]*

El estado pasa a **En proceso**, se crea el **árbol documental**, y se envían dos correos:

* Confirmación de aprobación
* Notificación de creación del árbol

---

### 3.6 Observar Registro – Customer Support

El usuario **Customer Support** abre el registro **En revisión** y selecciona “Rechazar”.
*[Descripción de imagen: Ventana con campo “Motivo de rechazo”.]*

Estado pasa a **En observación**, con mensaje de rechazo enviado por correo.

---

### 3.7 Observar Registro – Controller

El **Controller** abre registro **Pre-Aprobado** y selecciona “Rechazar”.
*[Descripción de imagen: Modal similar a la del Customer Support con campo “Motivo”.]*

El sistema actualiza a **En observación** y notifica por correo el rechazo.

---

### 3.8 Repositorio Documental

El **Gestor del Portal** o **Administrador** ingresa al módulo “Repositorio Documental”.
*[Descripción de imagen: Tabla de proyectos con íconos: Excel, Ir a ruta, Ver detalle.]*

Permite buscar, ver reportes, rutas y detalles.

#### 3.8.1 Visualizar Reporte del árbol documental

Seleccionar ícono **Excel**.
El sistema envía al correo el reporte del árbol documental.
*[Descripción de imagen: Ejemplo de archivo Excel recibido con estructura de carpetas y subcarpetas.]*

#### 3.8.2 Visualizar ruta en SharePoint

Seleccionar ícono **Ir hacia la ruta**.
El sistema abre una nueva ventana del sitio en SharePoint correspondiente al proyecto.
*[Descripción de imagen: Carpeta del proyecto en SharePoint con vista de archivos.]*

#### 3.8.3 Visualizar detalle del Servicio/Proyecto

Seleccionar ícono **Ver detalle del elemento**.
*[Descripción de imagen: Vista del proyecto con carpetas predefinidas y opciones para crear/adjuntar archivos.]*

* **Nueva Carpeta:** abre modal para nombrarla.
* **Adjuntar documento:** abre formulario con botón “Guardar”.
* **Ver documento:** ícono de ojo.
* **Eliminar documento:** ícono “X”.
  *[Descripción de imagen: Serie de capturas mostrando interfaz de subida de archivo y vista con opciones de descargar, ver, eliminar.]*

El sistema actualiza automáticamente las carpetas o documentos añadidos/eliminados.

#### 3.8.4 Cerrar un Servicio/Proyecto

Seleccionar botón “Cerrar”.
*[Descripción de imagen: Modal de confirmación con botones “Sí / No”.]*

El sistema cambia el estado a **Cerrado** y envía notificación por correo del cierre exitoso.

---

# GESTOR DOCUMENTAL

**V1.0**

