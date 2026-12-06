<p align="center"><img src="../../assets/sede-pop.svg" width="100%" alt="Puerto Plata (POP)"></p>

# ⛰️ Puerto Plata (POP)

[⬅ Volver al README](../../README.md)

**Sedes:** [🏛️ HQ](HQ-Santo-Domingo.md) · [🏙️ STI](Santiago.md) · [🌴 ROM](La-Romana.md) · [⛰️ POP](Puerto-Plata.md) · [🏖️ BAR](Barahona.md) · [🌐 ISP](ISP.md)

Sucursal regional con oficina general, ventas y TI. El gateway de cada VLAN reside en el router local.

## Ficha técnica

| Concepto | Detalle |
| --- | --- |
| **Router** | `R-POP` |
| **Área OSPF** | 3 |
| **Enlace WAN** | `134.0.0.16/30` · ISP `134.0.0.17` · router `134.0.0.18` |
| **Túnel GRE/IPsec a HQ** | `172.16.255.8/30` |
| **DHCP** | Router local (`R-POP`), que también cubre la VLAN 30. La VLAN 99 es de gestión con IP estática. |
| **Redundancia** | Dos switches de acceso interconectados por EtherChannel, con Rapid PVST+. Sin HSRP: el gateway es el router. |

## Direccionamiento por VLAN

| VLAN | Uso | Hosts +40 % | Subred | Máscara | Gateway | Broadcast |
| :--: | --- | :---: | --- | --- | --- | --- |
| 10 | Oficina general | 168 | `172.16.50.0/24` | `255.255.255.0` | `172.16.50.1` | `172.16.50.255` |
| 20 | Ventas | 84 | `172.16.51.0/25` | `255.255.255.128` | `172.16.51.1` | `172.16.51.127` |
| 30 | TI | 28 | `172.16.51.128/27` | `255.255.255.224` | `172.16.51.129` | `172.16.51.159` |
| 99 | Gestión | Reserva | `172.16.51.160/28` | `255.255.255.240` | `172.16.51.161` | `172.16.51.175` |

## Equipos y configuraciones

| Equipo | Rol | Configuración |
| --- | --- | --- |
| `R-POP` | Router de sede · spoke GRE/IPsec | [R-POP.md](../../configs/POP/R-POP.md) |
| `SW1-POP` | Acceso · usuarios | [SW1-POP.md](../../configs/POP/SW1-POP.md) |
| `SW2-POP` | Acceso · usuarios | [SW2-POP.md](../../configs/POP/SW2-POP.md) |

> [!NOTE]
> Esta sede se comunica con las demás a través de HQ (modelo *hub and spoke*).
