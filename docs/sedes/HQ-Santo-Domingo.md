<p align="center"><img src="../../assets/sede-hq.svg" width="100%" alt="Santo Domingo (HQ)"></p>

# 🏛️ Santo Domingo (HQ)

[⬅ Volver al README](../../README.md)

**Sedes:** [🏛️ HQ](HQ-Santo-Domingo.md) · [🏙️ STI](Santiago.md) · [🌴 ROM](La-Romana.md) · [⛰️ POP](Puerto-Plata.md) · [🏖️ BAR](Barahona.md) · [🌐 ISP](ISP.md)

Sede principal. Concentra el call center, la mayor parte de los usuarios, el centro de datos virtualizado y la salida al ISP. Es el *hub* de los túneles GRE/IPsec: todo el tráfico entre sucursales pasa por esta sede.

## Ficha técnica

| Concepto | Detalle |
| --- | --- |
| **Router** | `R-HQ` |
| **Área OSPF** | 0 |
| **Enlace WAN** | `134.0.0.0/29` · ISP `134.0.0.1` · router `134.0.0.2` |
| **Túneles** | Hub de `172.16.255.0/30`, `.4/30`, `.8/30` y `.12/30` |
| **NAT estático** | `134.0.0.3` ↔ `172.16.25.12` (servidor web) |
| **Enlaces internos** | `R-HQ`–`DSW1-HQ` `172.16.254.0/30` · `R-HQ`–`DSW2-HQ` `172.16.254.4/30` |
| **DHCP** | Servidor central `SERVER-DHCP` (`172.16.25.11`); los `DSW` reenvían con `ip helper-address`. Las VLAN 60 y 99 son estáticas. |
| **Redundancia** | Redundancia de capa 2 (EtherChannel y Rapid PVST+) y de capa 3 (HSRP entre `DSW1-HQ` y `DSW2-HQ`). El gateway de cada VLAN es una IP virtual HSRP. |

## Direccionamiento por VLAN

| VLAN | Uso | Hosts +40 % | Subred | Máscara | Gateway | Broadcast |
| :--: | --- | :---: | --- | --- | --- | --- |
| 10 | Call center | 1260 | `172.16.0.0/21` | `255.255.248.0` | `172.16.0.1` | `172.16.7.255` |
| 15 | Voz | 1260 | `172.16.8.0/21` | `255.255.248.0` | `172.16.8.1` | `172.16.15.255` |
| 20 | Ventas | 700 | `172.16.16.0/22` | `255.255.252.0` | `172.16.16.1` | `172.16.19.255` |
| 30 | Administración | 420 | `172.16.20.0/23` | `255.255.254.0` | `172.16.20.1` | `172.16.21.255` |
| 40 | Gerencia / RR. HH. | 280 | `172.16.22.0/23` | `255.255.254.0` | `172.16.22.1` | `172.16.23.255` |
| 50 | TI | 140 | `172.16.24.0/24` | `255.255.255.0` | `172.16.24.1` | `172.16.24.255` |
| 60 | Servidores | 9 | `172.16.25.0/27` | `255.255.255.224` | `172.16.25.1` | `172.16.25.31` |
| 99 | Gestión | Reserva | `172.16.25.64/26` | `255.255.255.192` | `172.16.25.65` | `172.16.25.127` |

## Equipos y configuraciones

| Equipo | Rol | Configuración |
| --- | --- | --- |
| `R-HQ` | Router de sede · hub GRE/IPsec · NAT | [R-HQ.md](../../configs/HQ/R-HQ.md) |
| `DSW1-HQ` | Distribución L3 · HSRP | [DSW1-HQ.md](../../configs/HQ/DSW1-HQ.md) |
| `DSW2-HQ` | Distribución L3 · HSRP | [DSW2-HQ.md](../../configs/HQ/DSW2-HQ.md) |
| `SW1-HQ` | Acceso · usuarios | [SW1-HQ.md](../../configs/HQ/SW1-HQ.md) |
| `SW2-HQ` | Acceso · usuarios | [SW2-HQ.md](../../configs/HQ/SW2-HQ.md) |
| `SW3-HQ` | Acceso · usuarios | [SW3-HQ.md](../../configs/HQ/SW3-HQ.md) |
| `SW4-HQ` | Acceso · usuarios | [SW4-HQ.md](../../configs/HQ/SW4-HQ.md) |
| `SW5-HQ` | Acceso · usuarios | [SW5-HQ.md](../../configs/HQ/SW5-HQ.md) |
| `SW6-HQ` | Acceso · usuarios | [SW6-HQ.md](../../configs/HQ/SW6-HQ.md) |
| `SW7-HQ` | Acceso · servidores | [SW7-HQ.md](../../configs/HQ/SW7-HQ.md) |
| `SW8-HQ` | Acceso · servidores | [SW8-HQ.md](../../configs/HQ/SW8-HQ.md) |

## Centro de datos

Los siete servicios del centro de datos viven en la VLAN 60. Consulta el [índice de servidores](../../server/README.md).

