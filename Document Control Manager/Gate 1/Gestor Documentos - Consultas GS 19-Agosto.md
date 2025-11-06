PREGUNTAS 19.08.24:

---

### DENTRO DEL FORMULARIO:

**- Se debe considerar la casilla fecha de inicio?**

No va a ser necesario que se ingrese esa fecha manualmente (se desestimó), pero sí es necesario que se pueda sacar un reporte de las fechas en las que se cambia el estado.  
Por ejemplo, exportar en Excel la fecha en la cual se puso en estado “En proceso” y así para cada estado. 

---

**- ¿Solo se tendrá una sola plantilla por cada tipo de servicio?**

Siempre se tendrá una plantilla vigente por cada tipo de servicio.  
Sin embargo, cuando el gestor realice alguna modificación o cree una nueva versión de alguna plantilla, la versión anterior debe quedar como histórico en caso quiera recuperarla. 

---

**- ¿Los usuarios se clasifican por rol? ¿O solo es un grupo de usuarios que se colocará?**

Los usuarios deben ser definidos por tipo de **ROL**.  
Cada rol tiene especificado qué acciones realizar.  

Desde el **mantenedor de accesos**, se debe poder asignar, modificar y retirar el rol a un usuario.

---

**- ¿Todos los campos son obligatorios? (Excepto el adjunto “otros” para iniciar la aprobación)**

Todos los campos son obligatorios para iniciar el flujo de aprobación.  

Solo cuando el registro se guarda como **Draft**, los campos mínimos requeridos son:  

- **Nombre del servicio o proyecto:** campo de texto y número (30 caracteres aprox.)  
- **Descripción del Servicio o proyecto:** campo de texto y número (90 caracteres aprox.)  
- **Nro de OPP:** campo de texto y número (20 caracteres aprox.)  
- **Nro de Orden de compra:** campo de texto y número (20 caracteres aprox.)

---

### MÓDULO DOCUMENTARIO

**- ¿Dónde van a estar guardados los documentos del proyecto, en el mismo site del aplicativo o en un site diferente?**

Se tendrá un **único Site de SharePoint exclusivo** para la herramienta y documentación.

---

**- ¿Cuántas plantillas hay por cada tipo de servicio/proyecto/reventa?**

Siempre se tendrá una plantilla vigente por cada tipo de servicio y se podrá elegir una de ellas al momento de hacer el registro:  

1. **Reventa** → plantilla más corta  
2. **Servicio** → plantilla más extensa  
3. **Proyecto** → plantilla más completa  

Sin embargo, cuando el gestor realice alguna modificación o cree una nueva versión de alguna plantilla, la versión anterior debe quedar como histórico en caso quiera recuperarla.

---

**- ¿Qué información se necesita dentro del Excel exportable del repositorio documental y quiénes tienen acceso a su descarga?**

Se debe considerar:  

- Nombre raíz principal (Servicio)  
- Nombre de las subcarpetas  
- Documentos cargados en cada subcarpeta  
- Tamaño  
- Fecha de creación  
- Usuario creador  
- Fecha de modificación  
- Usuario modificación  
- Fechas de cada cambio de estado  
- Nombre del servicio o proyecto  
- Descripción del Servicio o proyecto  
- Nro de OPP  
- Nro de Orden de compra  
- Monto  
- Moneda  
- Service category  
- Cliente  
- Dueño de la orden  
- Customer Support  
- Controller  
- Ingreso de Usuarios

---

**- Para el cierre, ¿cómo interviene el Excel con la información de los repositorios?**

Se debería notificar al usuario que está cerrando el Proyecto/Servicio (en este caso puede ser el Customer Support o Usuario que fueron definidos para cargar documentos).

---

**- Después del cierre, ¿pueden seguir accediendo a las carpetas del Módulo Documental o solo a la carpeta de post soporte?**

Sí, los usuarios deberían continuar con el acceso a todas las carpetas.  
También el Administrador total y Gestor.
