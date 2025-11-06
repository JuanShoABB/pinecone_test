# Project Charter: Document Control Manager (DCM) - /Gate 0

## Información del Documento

| Atributo | Valor |
| :--- | :--- |
| **PREPARADO** | 2024-08-01, PM. José A Freites |
| **APROBADO** | 2024-08-01, Country IS Manager. Jesús Soto |
| **OWNING ORGANIZATION** | PEABB |
| **STATUS** | Approved |
| **DOCUMENT KIND** | Project Charter |
| **DOCUMENT ID.** | 9AAD133729-0021 |
| **REV.** | E |
| **LANG.** | sp |
| **SECURITY LEVEL** | Internal |
| **PAGE** | 1/12 |

-----

## 1\. PREPARADO POR Y APROBACIONES

### 1.1. Preparado por:

  * **Nombre:** Jose A Freites
  * **Rol:** Project Manager Non-ERP

### 1.2. Revisado por:

  * **Nombre:** Claudio Reler
  * **Rol:** IS Support Process Specialist (Non-ERP) for ARABB
  * **Nombre:** Dayanni Landecho
  * **Rol:** IS Support Process Specialist (Non-ERP) for PEABB

### 1.3. Aprobado por IS Country Manger

  * **Nombre:** Jesús Soto
  * **Rol:** Country IS Manager AR-PE-UY-PAY

### 1.4. Aprobado por Sponsor

  * **Nombre:** Julio Loaiza
  * **Rol:** Local Division Manager - Service Manager

### 1.5. Aprobado por Aplication Owner

  * **Nombre:** Luis Maguiño
  * **Rol:** Quality Manager (EL)

-----

## 2\. PROJECT PROPOSAL

Adaptar el funcionamiento del SharePoint documentario al proceso de Electrification service para que le permita administrar los documentos de los servicios y proyectos de manera centralizada y de fácil acceso.

-----

## 3\. PROJECT DEFINITION

### 3.1. Background

La gestión y administración efectiva de documentos son esenciales para la organización, garantiza la eficiencia operativa, la transparencia y colaboración.

Actualmente el área de Electrification presenta desafíos significativos en la gestión de documentos tales como dispersión de archivos en múltiples plataformas, versionamientos, dificultad de acceso y la falta de un sistema centralizado que permita un seguimiento y control adecuado.

Esta situación no solo genera ineficiencias y pérdidas de tiempo, sino que también aumenta el riesgo de errores y perdida de información valiosa. En respuesta a estos desafíos, emerge la necesidad de implementar un sistema de control documental centralizado. Este sistema permitirá gestionar y administrar todos los documentos relacionados con nuestros servicios y proyectos de manera eficiente y accesible para obtener una excelencia operativa.

### 3.2. Business Case

El propósito de este proyecto es desarrollar e implementar un sistema de control documental que permita gestionar y administrar los documentos de manera centralizada y de fácil acceso. Se busca mejorar la eficiencia operativa, reducir riesgos y facilitar la colaboración entre equipos.

### 3.3. Project Objectives and Desired Outcomes

Diseñar, construir, probar e implementar una solución para el área de Electrification que permita gestionar el control documental, que mejore el acceso a los documentos, facilitando la colaboración, cumpliendo con las normativas.

### 3.4. Project Scope

Adaptar el funcionamiento del SharePoint documentario para que permita gestionar y administrar los documentos de los servicios y proyectos de manera centralizada y de fácil acceso.

#### 3.4.1. In Scope

  * Implementar un sistema de gestión documental que cumpla con los requisitos de la organización.
  * Centralización de Documentos estableciendo una estructura y nomenclatura coherente que permita un acceso fácil y rápido a los documentos.
  * Control de acceso y seguridad implementando medidas para proteger los documentos, configurando los permisos y estableciendo roles por usuarios.
  * Automatización de Flujo de trabajo para la aprobación y seguimiento, configurando las notificaciones automáticas y estableciendo estados en los documentos.
  * Control y gestión de documento por un periodo que no mayor a 05 años.

#### 3.4.2. Out of Scope

  * No se agregarán nuevas funcionalidades, ni está contemplado la integración con sistemas futuros.

### 3.5. Project Requirements

#### 3.5.1 Funcionales

  * **Orientado a la gestión de aplicaciones**
      * La aplicación deberá permitir gestionar todos los documentos bajo un nuevo orden y registro.
      * La funcionalidad de la herramienta estará complementada en el RFI.
      * La aplicación deberá considerar un módulo de mantenimiento para:
          * Gestión de usuarios (roles y perfiles)
          * Manejo de plantillas (arboles documentario)
  * **Orientado a la seguridad de aplicaciones**
      * La aplicación deberá manejarse bajo las políticas y estándares de ciberseguridad de ABB.
  * **Orientado al soporte de aplicaciones**
      * La aplicación recibirá soporte (incidentes/problema) bajo la metodología run del área Non-ERP.
  * **Orientado a usuarios finales**
      * Los usuarios tendrán acceso a la aplicación bajo el control de los administradores manejado por el proceso ITSM utilizado en ServiceNow.

#### 3.5.2 No Funcionales

  * El proyecto deberá ser manejado bajo la metodología del modelo ABB Project Gate para IS.
  * El resultado del proyecto deberá estar debidamente registrado y documentado en ServiceNow CMDB y Ardoq.

### 3.6. Project Outputs

Una nueva aplicación para la gestión y el control de documentos, que será utilizado por los usuarios del área de Electrification.

### 3.7. Project Budget and Investment approvals

El costo del proyecto será de 1 KUSD con una desviación estimada de +/- 35%.

### 3.8. Constraints, Assumptions and Dependencies

#### 3.8.1. Constraints

  * Presupuesto a ejecutar es de USD $1K.
  * Aprobación formal del proyecto por los Project Sponsors.
  * Tiempo de ejecución cuatro (4) meses.
  * Tiempo máximo para la finalización de proyecto (Gate 05 mover a producción) 15 de Noviembre 2024.

#### 3.8.2. Assumptions

  * Basado en la tecnología Microsoft Power Platform, está ampliamente disponible y se utiliza en ABB en diferentes Divisiones de Negocio, estamos asumiendo que la Automatización de Procesos Global La estrategia NonERP es altamente compatible y está alineada con las estrategias globales (EL). Es por eso que esperamos recibir aprobaciones formales de las divisiones (PA) y (EL) para continuar con este proyecto.

#### 3.8.3. Dependencies

  * Obtener la aprobación formal de $(PA)/(EL)$ Responsable de NonERP relacionado con la arquitectura presentada en el Anexo -02.

### 3.9. Key Stakeholders

| \# | Stakeholder | Name(s) | E-mail address |
| :--- | :--- | :--- | :--- |
| 1 | IS (Non-ERP) Application Lead (PE) | Dayanni Landecho | Dayanni.landecho@pe.abb.com |
| 2 | IS (Non-ERP) Application Lead (ARG) | Claudio Reler | Claudio.reler@ar.abb.com |
| 3 | IS Project Manager | José Freites | Jose-alberto.freites-cardenas@ar.abb.com |
| 4 | Country IS Manager PE-AR-UY-PY | Jesús Soto | Jesus.soto@pe.abb.com |
| 5 | Local Division Manager - Service Manager | Julio Loayza | julio.loaiza@pe.abb.com |
| 6 | Quality Manager (EL) | Luis Maguiño | luis.maguino-llontop@pe.abb.com |
| 7 | Jefe Proyecto (G\&S) | Lady Chuquizuta | Lady.chuquizuta@gestionysistemas.com |
| 8 | Support Partner (G\&S) | Alexander Paisig | Alexander.paisig@gestionysistemas.com |

-----

## 4\. PROJECT APPROACH

### 4.1. Project Methodology

La metodología utilizada para este proyecto es: **ABB Gate Model para IS (Full/Light Waterfall)**.

#### Descripción del Diagrama: Business Decision Process (Waterfall approach)

El diagrama muestra un proceso secuencial de 7 fases con "Gates" (puntos de decisión) entre cada una:

1.  **Fase: Scope**
      * **Gate 1:** Project ready to start. Objectives concluded.
2.  **Fase: Requirements**
      * **Gate 2:** Project Scope concluded.
3.  **Fase: Design**
      * **Gate 3:** Requirements and Business Case concluded.
4.  **Fase: Development**
      * **Gate 4:** High level design concluded.
5.  **Fase: Validation**
      * **Gate 5:** Project tested and ready for validation.
6.  **Fase: Implementation**
      * **Gate 6:** Project ready for go-live and implementation.
7.  **Fase: Benefits Delivery**
      * **Gate 7:** Project ready for handover to operations.
      * **(Final Gate):** Project ready to close.

### 4.2. Project Governance and Organization

#### Descripción del Organigrama

El organigrama del proyecto está estructurado jerárquicamente:

1.  **Country SteeCo (Executive Sponsor)**
      * Julio Loaiza
      * Jesús Soto
2.  **(Reportando a SteeCo) PM TEAM**
      * José Freites
      * Dayanni Landecho
      * Claudio Reler
3.  **(Reportando a PM TEAM) Cuatro Ramas Principales:**
      * **IS TEAM**
          * NonERP Leaders (Dayanni Landecho, Claudio Reler)
      * **Local Division Manager (Julio Loaiza)**
          * Quality Manager Specialist (EL) (Luis Maguiño)
      * **EXTERNAL PARTNER (G\&S)**
          * Consultor Power Platform
          * Analista QA
      * **PROJECT QUALITY ASSUARANCE**
          * Lisbeth Gámez

### 4.3. Project RACI Chart

**Leyenda:**

  * **R** = Responsible (Responsable)
  * **A** = Accountable (Aprobador)
  * **C** = Consulted (Consultado)
  * **I** = Informed (Informado)

| Project Phases | Work Name | Project sponsor | IS Manager | IS Non-Erp Lead | IS Project Manager | Development Team | QA & Testing Team | Cut-over Manager | Business Users |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Proj Prep | Selection & onboarding of Project Manager | R | | | | | | | |
| Initiation | Create / Update Project Charter (Business case, Feasibility study, Scope, Requirements, Cost/ budget, Timeline, Milestones, Risk & Assumptions) | A | C | C | R | | | | |
| Planning | Create/Update Project Plan | I | I | C | A/R | | | | |
| Planning | Estimate Project Cost | I | I | C | A/R | | | | |
| Planning / Execution / Control | Update Cost/Budget/Time schedule | | I | C | A/R | | | | |
| Planning | Perform Project Baselining for approval | | | C | A/R | | C | | |
| Planning | Approval of Project Baseline | I | R/A | C | A | | | | |
| Planning | Create Organization / Roles | | | C | A/R | | | | |
| Planning | Identify Resources & stakeholders | | C | C | A/R | | | | |
| Closure | Resources released | | I | R/C | A/R | | | | |
| Planning & Execution | Identify Risk & initiate evaluation | | C/I | C/I | A/R | | | | |
| Planning | Project Deliverables and scope documented | | | C | A | | | | |
| Planning | Gather Requirements | | | R | A | | | | C |
| Planning | Prepare Detailed Req specification & create traceability matrix | | | R | A | | | | |
| Planning | Change management control process established (for scope, time, cost) | I | I | | A/R | | | | |
| Planning / Execution / Control | Document Changes in scope/requirements & perform impact analysis | | | R | A | C | | | |
| Planning / Execution / Control | Approval of Change Request | A/R | C | | C/I | | | | |
| Planning | Create Functional Design Specification | | I | R | A | | | | |
| Planning | Approve Functional Design Specification | | | R | A | | | | |
| Planning | Create Technical Design Specification | | | R | A | | | | |
| Planning | Create Solution Design (with Architecture) | | | R | A | | | | |
| Planning | Initiate Architecture review | | | R | A | | | | |
| Planning | Architecture approval | | | R | A | | | | |
| Planning | Test Strategy, Approach | | C | C | A | | R | | |
| Planning | Approval for Test Strategy, Approach | | C | R | A | C | C | | |
| Planning | Data Migration Strategy, Approach and Verification Reports | | C | R | A | | | | C |
| Planning | Create Training Plan | | I | R | A | | C | | C |
| Execution | Develop Software | | | C | A | R | | | |
| Execution | Develop unit test plans | | | C | A | R | R | | |
| Execution | Develop Cut-over Plan (incl rollback plan) | I | C | R | A | C | C | R | |
| Execution | Create System / Integration Test Plan | | I | R | A | C | R | | I |
| Execution | Create UAT Test Plans | | I | C | A | C | R | | C |
| Execution | Perform UAT | | I | C | I | C | C | | R |
| Execution | UAT Bug Fixing | | | C | A | R | C | | I |
| Execution | UAT acceptance | I | I | I | I | | | | R |
| Execution | Cutover/System deployment | | I | | A | R | I | | |
| Execution | Post go-live Support (hypercare) | | I | R | A | R | C | | |
| Execution/Closure | IGAR entry/update if applicable | | I | I | C | | | | |
| Execution/Closure | Handover to Operations | | | R | A | R | C | | |
| Execution/Closure | Lessons learnt collected | | | R | A/R | R | R | | |
| Closure | Operation and support processes are working well | | I | R | I | | | | |
| Closure | Project closure | I | I | C | A/R | | | | |
| All phases | Update and maintain all project records | | | | A/R | | | | |

### 4.4. Project Controls

  * Reunión operacional con equipo de proyecto, frecuencia: 1 (una) vez por semana o cuando el equipo lo requiera.
  * Reunión de seguimiento de proyecto (Product Owner, PM G\&S, Team ABB), frecuencia 1 (una) vez por semana.
  * Reunión con SteeCo, frecuencia: 1 (una) vez por mes o cuando el equipo lo requiera.
  * Reunión funcional, frecuencia 1 (una) vez por mes o cuando el equipo lo requiera.
  * Reunión de calidad, frecuencia 1 (una) vez por mes o cuando el equipo lo requiera.

### 4.5. Quality Management

  * Los criterios de aceptación de la calidad se basarán en la aceptación formal por escrito del usuario final (propietario).
  * Los patrocinadores del proyecto firman por cada revisión del Gate.
  * Revisión de la línea base del cronograma del proyecto y manteniéndolo bajo el tiempo del proyecto / costos / alcance esperado.

### 4.6. Risk Management

A continuación, se presentan los riesgos preliminares identificados:

1.  **Asociado a la Gestión de Proyectos:** retraso en el desarrollo por parte del proveedor.
2.  **Asociado a la Aceptación del Usuario Final:** retraso en las reuniones de planificación con el equipo de SteeCo y el Proveedor.
3.  **Asociado a la Solicitud de Servicio Global IS/Gestión de Cambios:** No cumplir con la lista de riesgo de seguridad de la.
4.  **Asociado a la Administración de ABB:** Retraso por parte del área contable para el pago a proveedores.

### 4.7. Project Management Documentation and Deliverables

#### 4.7.1. Project Documentation

Toda la documentación del proyecto estará en la siguiente dirección de SharePoint: `PEABB_IS - 1 ABB Project Management - Todos los documentos (sharepoint.com)`

#### 4.7.2. Project Deliverables

El resultado del proyecto es una nueva aplicación desarrollada en Power App para el control y gestión de documentos.

  * Sesiones de taller en Gate 4 y Gate 5.
  * Manuales funcionales/operativos para usuarios finales.
  * Sesiones de soporte al usuario final.

### 4.8. Change Management

Cualquier cambio solicitado debe ser aprobado de acuerdo con la siguiente matriz:

| Nombre | Rol | Responsabilidad |
| :--- | :--- | :--- |
| José Freites | Project Manager NON-ERP | Evaluar el control de cambio solicitado. Verificar el impacto en: Alcance, Costo y Tiempo |
| Dayanni Landecho<br>Claudio Reler<br>Luis Maguiño | NON-ERP Lead<br>Quality Manager (EL) | Solicitar la aprobación del control de cambio<br>Solicitar la aprobación del control de cambio |
| Jesús Soto | IS Country Manager | Revisar el impacto, Aprobar/Rechazar control de cambio |
| Julio Loayza | Local Division Manager - Service Manager | Aprobar/Rechazar control de cambio |

### 4.9. Communication Strategy

Cualquier cambio que surja con relación a este proyecto deberá seguir la siguiente matriz de aprobación:

| Nombre | Rol | Responsabilidad |
| :--- | :--- | :--- |
| Claudio Reler<br>Dayanni Landecho | NON-ERP Lead | Presentar un reporte progresivo del proyecto<br>Usar e-mail y SharePoint para consolidar y mantener actualizado toda la información del proyecto |
| José Freites | Project Manager NON-ERP | Proporcionar un estado del proyecto a alto nivel. |
| Jesús Soto<br>Julio Loayza<br>Luis Maguiño | SteeCo | Proporcionar Aprobación/Rechazo relacionado a la información presentada y a las fases del proyecto. |

-----

## 6\. DOCUMENT REVISIONS

| Rev. Ind. | Page (P) / Chapter (C) | Description | Date / Dept./Initials |
| :--- | :--- | :--- | :--- |
| A | All Pages | Initial Revision | 01.08.2024/IS |
| B | Section 3.9 | Stakeholder role qualifications | 01.08.2024/IS |
| C | Section 3.8 | Budget to be executed<br>Formal approval by sponsors<br>Execution time. | 01.08.2024/IS |
| D | All Pages | Moved to new template | Agosto 1, 2024/ PM Jose Freites/JF |
| E | Section 3.4-3.7 | Actualization of information | November 1, 2024 / PM Jose Freites/JF |

-----