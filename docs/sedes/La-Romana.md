<p align="center"><img src="../../assets/sede-rom.svg" width="100%" alt="La Romana (ROM)"></p>

# 🌴 La Romana (ROM)

[⬅ Volver al README](../../README.md)

**Sedes:** [🏛️ HQ](HQ-Santo-Domingo.md) · [🏙️ STI](Santiago.md) · [🌴 ROM](La-Romana.md) · [⛰️ POP](Puerto-Plata.md) · [🏖️ BAR](Barahona.md) · [🌐 ISP](ISP.md)

Sucursal regional con oficina general, ventas y TI. El gateway de cada VLAN reside en el router local.

## Ficha técnica

| Concepto | Detalle |
| --- | --- |
| **Router** | `R-ROM` |
| **Área OSPF** | 2 |
| **Enlace WAN** | `134.0.0.12/30` · ISP `134.0.0.13` · router `134.0.0.14` |
| **Túnel GRE/IPsec a HQ** | `172.16.255.4/30` |
| **DHCP** | Router local (`R-ROM`), que también cubre la VLAN 30. La VLAN 99 es de gestión con IP estática. |
| **Redundancia** | Dos switches de acceso interconectados por EtherChannel, con Rapid PVST+. Sin HSRP: el gateway es el router. |

## Direccionamiento por VLAN

| VLAN | Uso | Hosts +40 % | Subred | Máscara | Gateway | Broadcast |
| :--: | --- | :---: | --- | --- | --- | --- |
| 10 | Oficina general | 168 | `172.16.48.0/24` | `255.255.255.0` | `172.16.48.1` | `172.16.48.255` |
| 20 | Ventas | 84 | `172.16.49.0/25` | `255.255.255.128` | `172.16.49.1` | `172.16.49.127` |
| 30 | TI | 28 | `172.16.49.128/27` | `255.255.255.224` | `172.16.49.129` | `172.16.49.159` |
| 99 | Gestión | Reserva | `172.16.49.160/28` | `255.255.255.240` | `172.16.49.161` | `172.16.49.175` |

## Equipos y configuraciones

| Equipo | Rol | Configuración |
| --- | --- | --- |
| `R-ROM` | Router de sede · spoke GRE/IPsec | [R-ROM.md](../../configs/ROM/R-ROM.md) |
| `SW1-ROM` | Acceso · usuarios | [SW1-ROM.md](../../configs/ROM/SW1-ROM.md) |
| `SW2-ROM` | Acceso · usuarios | [SW2-ROM.md](../../configs/ROM/SW2-ROM.md) |

> [!NOTE]
> Esta sede se comunica con las demás a través de HQ (modelo *hub and spoke*).
