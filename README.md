<div align="center">

<img src="assets/banner.svg" alt="CECOMSA · Nexora Technologies" width="100%">

<br>

![Plataforma](https://img.shields.io/badge/Plataforma-PNETLab-2E75B6?style=for-the-badge&labelColor=0B1F3A)
![Sedes](https://img.shields.io/badge/Sedes-5-2E75B6?style=for-the-badge&labelColor=0B1F3A)
![Privada](https://img.shields.io/badge/Red%20privada-172.16.0.0%2F16-2E75B6?style=for-the-badge&labelColor=0B1F3A)
![Pública](https://img.shields.io/badge/Red%20p%C3%BAblica-134.0.0.0%2F27-2E75B6?style=for-the-badge&labelColor=0B1F3A)
![OSPF](https://img.shields.io/badge/OSPF-Multi%C3%A1rea-2E75B6?style=for-the-badge&labelColor=0B1F3A)
![VPN](https://img.shields.io/badge/VPN-GRE%20%C2%B7%20IPsec-2E75B6?style=for-the-badge&labelColor=0B1F3A)

**Diseño e implementación de red corporativa multisede**

*Nexora Technologies, S.R.L. · Diciembre 2026*

<br>

<a href="diagramas/topologia-pnetlab.png"><img src="diagramas/topologia-pnetlab.png" alt="Topología de red en PNETLab" width="94%"></a>

</div>

<img src="assets/divider.svg" width="100%" alt="">

<a id="descarga"></a>
## 📥 Descarga de la topología

> [!IMPORTANT]
> Aquí puedes descargar el archivo de la topología del proyecto para abrirlo directamente en tu servidor PNETLab.

**🔗 Enlace de descarga** (reemplaza el texto de abajo por tu enlace):

```text
[Pega aquí el enlace de descarga de la topología]
```

<p align="center">
  <a href="PEGA_AQUI_EL_ENLACE"><img src="https://img.shields.io/badge/Descargar-Topolog%C3%ADa%20PNETLab%20%C2%B7%20.unl-29C5F6?style=for-the-badge&labelColor=0B1F3A" alt="Descargar topología"></a>
</p>

Enlace visible: [https://PEGA-AQUI-EL-ENLACE](https://PEGA-AQUI-EL-ENLACE)

| Dato | Detalle |
| --- | --- |
| **Formato del archivo** | `.unl` (laboratorio PNETLab: `Proyecto_Final__EMPRESA_3.unl`). Si se entrega comprimido: `.zip` |
| **Contenido** | 54 nodos: 6 routers · 22 switches · 7 servidores · 19 VPCS |
| **Plataforma** | PNETLab (servidor propio o en la nube) |
| **Routers** | Imagen IOL L3 (`i86bi_linux-adventerprisek9…`) |
| **Switches** | Imagen IOL L2 (usada también por los `DSW`) |
| **Servidores** | Docker: `kalinet/desktop` y `kalinet/pc` |

> [!NOTE]
> **Requisitos para abrirlo:** importar el `.unl` en PNETLab (*Import → Labs*), disponer de las imágenes IOL y Docker indicadas, y contar con recursos suficientes para 54 nodos. El laboratorio no trae configuraciones guardadas: se aplican desde [`configs/`](configs/).

<img src="assets/divider.svg" width="100%" alt="">

<a id="indice"></a>
## 📑 Índice

1. [📖 Presentación](#presentacion)
2. [⚙️ Aspectos generales](#aspectos)
3. [📍 Sedes](#sedes)
4. [📊 Direccionamiento](#direccionamiento)
5. [🖥️ Servidores y servicios](#servidores)
6. [🔐 Seguridad](#seguridad)
7. [🧪 Pruebas y documentación](#docs)
8. [💰 Cotización](#cotizacion)
9. [👥 Equipo de ingeniería](#equipo)
10. [📂 Estructura del repositorio](#estructura)
11. [📜 Licencia](#licencia)

<img src="assets/divider.svg" width="100%" alt="">

<a id="presentacion"></a>
## 📖 Presentación

**CECOMSA** opera con cinco sedes interconectadas: la sede principal en **Santo Domingo (HQ)** y las sucursales de **Santiago (STI)**, **La Romana (ROM)**, **Puerto Plata (POP)** y **Barahona (BAR)**.

**Nexora Technologies, S.R.L.**, dirigida por su CEO y Directora General **Marializ Beltre**, diseñó e implementó la red en el emulador **PNETLab**: direccionamiento VLSM con un crecimiento previsto del 40 %, enrutamiento OSPF multiárea, túneles GRE/IPsec, alta disponibilidad en capas 2 y 3, servicios en un centro de datos virtualizado y seguridad en todos los dispositivos.

> [!NOTE]
> Toda comunicación entre sucursales pasa por HQ: Santiago → HQ → La Romana · Puerto Plata → HQ → Barahona.

<a id="aspectos"></a>
## ⚙️ Aspectos generales

| Aspecto | Detalle |
| --- | --- |
| **Red privada** | `172.16.0.0/16`, crecimiento previsto del 40 % |
| **Red pública simulada** | `134.0.0.0/27` |
| **Enrutamiento** | OSPF multiárea: HQ y túneles en el área 0 · STI 1 · ROM 2 · POP 3 · BAR 4 |
| **VPN** | Túneles GRE/IPsec HQ ↔ sucursales |
| **NAT estático** | `134.0.0.3` ↔ `172.16.25.12` (servidor web) |
| **Alta disponibilidad** | EtherChannel (LACP), Rapid PVST+ y HSRP en HQ y Santiago |
| **Seguridad** | SSHv2, AAA/RADIUS, ACL, Port Security, DHCP Snooping y DAI |
| **Servicios** | DHCP, DNS, web, correo, RADIUS, NFS, NTP, Syslog, SNMP, TFTP y QoS de voz |

| Tipo de equipo | Cant. | Nodos |
| --- | :---: | --- |
| Routers IOL (L3) | 6 | `R-ISP`, `R-HQ`, `R-STI`, `R-ROM`, `R-POP`, `R-BAR` |
| Switches de distribución L3 | 4 | `DSW1-HQ`, `DSW2-HQ`, `DSW1-STI`, `DSW2-STI` |
| Switches de acceso | 18 | HQ: SW1–SW8 · STI: ASW1–ASW4 · ROM, POP, BAR: SW1 y SW2 |
| Servidores (Docker) | 7 | DNS, DHCP, WEB, CORREO, RADIUS, NFS, OPERACIONES |
| PC virtuales (VPCS) | 19 | HQ 6 · STI 4 · ROM 3 · POP 3 · BAR 3 |

<a id="sedes"></a>
## 📍 Sedes

| Sede | Router | Área OSPF | Enlace WAN |
| --- | --- | :---: | --- |
| 🏛️ **[Santo Domingo (HQ)](docs/sedes/HQ-Santo-Domingo.md)** | `R-HQ` | 0 | `134.0.0.0/29` |
| 🏙️ **[Santiago (STI)](docs/sedes/Santiago.md)** | `R-STI` | 1 | `134.0.0.8/30` |
| 🌴 **[La Romana (ROM)](docs/sedes/La-Romana.md)** | `R-ROM` | 2 | `134.0.0.12/30` |
| ⛰️ **[Puerto Plata (POP)](docs/sedes/Puerto-Plata.md)** | `R-POP` | 3 | `134.0.0.16/30` |
| 🏖️ **[Barahona (BAR)](docs/sedes/Barahona.md)** | `R-BAR` | 4 | `134.0.0.20/30` |
| 🌐 **[Proveedor de Internet (ISP)](docs/sedes/ISP.md)** | `R-ISP` | — | — |

Cada ficha incluye direccionamiento por VLAN, equipos y enlaces a sus configuraciones.

<a id="direccionamiento"></a>
## 📊 Direccionamiento

### Enlaces WAN (público)

| Enlace | Red | ISP | Router |
| --- | --- | --- | --- |
| HQ ↔ ISP | `134.0.0.0/29` | `134.0.0.1` | `134.0.0.2` |
| Santiago ↔ ISP | `134.0.0.8/30` | `134.0.0.9` | `134.0.0.10` |
| La Romana ↔ ISP | `134.0.0.12/30` | `134.0.0.13` | `134.0.0.14` |
| Puerto Plata ↔ ISP | `134.0.0.16/30` | `134.0.0.17` | `134.0.0.18` |
| Barahona ↔ ISP | `134.0.0.20/30` | `134.0.0.21` | `134.0.0.22` |

### Túneles GRE/IPsec

| Túnel | Red |
| --- | --- |
| HQ – Santiago | `172.16.255.0/30` |
| HQ – La Romana | `172.16.255.4/30` |
| HQ – Puerto Plata | `172.16.255.8/30` |
| HQ – Barahona | `172.16.255.12/30` |

### Enlaces internos

| Enlace | Red |
| --- | --- |
| `R-HQ` – `DSW1-HQ` | `172.16.254.0/30` |
| `R-HQ` – `DSW2-HQ` | `172.16.254.4/30` |
| `R-STI` – `DSW1-STI` | `172.16.254.8/30` |
| `R-STI` – `DSW2-STI` | `172.16.254.12/30` |

La tabla completa por VLAN está en la ficha de cada sede y en [`diagramas/vlsm.jpeg`](diagramas/vlsm.jpeg).

<a id="servidores"></a>
## 🖥️ Servidores y servicios

Centro de datos en la **VLAN 60 de HQ** (`172.16.25.0/27`) · dominio `pnetlab.local`.

| Servidor | IP | Servicio |
| --- | --- | --- |
| [`SERVER-DNS`](server/servidor-dns.md) | `172.16.25.10` | DNS |
| [`SERVER-DHCP`](server/servidor-dhcp.md) | `172.16.25.11` | DHCP |
| [`SERVER-WEB`](server/servidor-web.md) | `172.16.25.12` | Web |
| [`SERVER-CORREO`](server/servidor-correo.md) | `172.16.25.13` | Correo |
| [`SERVER-RADIUS` y NFS](server/servidor-radius-nfs.md) | `172.16.25.14` | AAA y archivos compartidos |
| [`SERVER-OPERACIONES`](server/servidor-operaciones.md) | `172.16.25.15` | NTP · Syslog · SNMP · TFTP |

<a id="seguridad"></a>
## 🔐 Seguridad

- Políticas de cuentas, SSHv2, AAA/RADIUS y segregación por VLAN con ACL.
- Port Security, DHCP Snooping, Dynamic ARP Inspection y VLAN nativa dedicada.
- Plantilla común: [`configs/plantilla-seguridad.md`](configs/plantilla-seguridad.md).

<a id="docs"></a>
## 🧪 Pruebas y documentación

| Documento | Contenido |
| --- | --- |
| [seguridad-red-pnetlab.pdf](docs/seguridad-red-pnetlab.pdf) | Matriz de amenazas, políticas y pruebas de seguridad |
| [documentacion-automatizacion-pruebas.pdf](docs/documentacion-automatizacion-pruebas.pdf) | Plan de pruebas, bitácora, evidencias y respaldo |
| [cotizacion-presupuesto.pdf](docs/cotizacion-presupuesto.pdf) | Presupuesto y cotización de equipos y servicios |
| [verificacion.md](configs/automatizacion/verificacion.md) | Comandos de verificación por módulo |
| [backup_cecomsa.py](configs/automatizacion/backup_cecomsa.py) | Script de respaldo de configuraciones |

<a id="cotizacion"></a>
## 💰 Cotización

| Concepto | USD |
| --- | ---: |
| Equipos y material | $119,219.29 |
| Servicios (cableado, soporte, instalación) | $19,671.54 |
| **Total sin impuestos** | **$138,890.83** |
| **Total con ITBIS 18 %** | **$163,891.18** |

> Precios de referencia consultados el 4 de diciembre de 2026. No constituyen una oferta formal.

<a id="equipo"></a>
## 👥 Equipo de ingeniería

**Dirección:** Marializ Beltre · CEO y Directora General, Nexora Technologies, S.R.L.

| Integrante | Matrícula | Rol | Responsabilidad |
| --- | :---: | --- | --- |
| **Gabriel** | — | Arquitecto de Red y Responsable de Conmutación | Diseña la estructura base y garantiza la conectividad interna de alta disponibilidad |
| **Randolf Medina** | 2025-1620 | Ingeniero de Enrutamiento y WAN | Interconecta las sedes y asegura el tráfico externo eficiente |
| **Valerie Christal Echavarría Sosa** | 2024-0319 | Ingeniera de Seguridad | Protege la infraestructura frente a amenazas y accesos no autorizados |
| **Ely Alexander Sánchez Hernández** | 2025-0819 | Ingeniero de Servicios y Operaciones | Despliega y mantiene activos los servicios críticos del negocio |
| **Jeiren Félix Reyes Colón** | 2025-0732 | Ingeniero de Automatización, Documentación y Pruebas | Estandariza procesos, valida el rendimiento y audita la operación |

<a id="estructura"></a>
## 📂 Estructura del repositorio

```text
Nexora-CECOMSA/
├── assets/          Banners, logo y separadores (SVG)
├── configs/         Configuración por sede y equipo
│   ├── HQ/ STI/ ROM/ POP/ BAR/ ISP/
│   ├── automatizacion/
│   └── plantilla-seguridad.md
├── diagramas/       Topología PNETLab, topología lógica y VLSM
├── docs/            Documentación y fichas por sede
│   └── sedes/
├── imagenes/        Láminas de roles del equipo
│   └── roles/
├── server/          Servicios del centro de datos
├── LICENSE
└── README.md
```

<a id="licencia"></a>
## 📜 Licencia

Distribuido bajo licencia MIT. Consulta [`LICENSE`](LICENSE).

<div align="center">

<img src="assets/logo.svg" width="56" alt="Nexora">

**Nexora Technologies, S.R.L.** · Redes · Seguridad · Servicios

</div>
