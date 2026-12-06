<p align="center"><img src="../../assets/sede-bar.svg" width="100%" alt="Barahona (BAR)"></p>

# 🏖️ Barahona (BAR)

[⬅ Volver al README](../../README.md)

**Sedes:** [🏛️ HQ](HQ-Santo-Domingo.md) · [🏙️ STI](Santiago.md) · [🌴 ROM](La-Romana.md) · [⛰️ POP](Puerto-Plata.md) · [🏖️ BAR](Barahona.md) · [🌐 ISP](ISP.md)

Sucursal regional con oficina general, ventas y TI. El gateway de cada VLAN reside en el router local.

## Ficha técnica

| Concepto | Detalle |
| --- | --- |
| **Router** | `R-BAR` |
| **Área OSPF** | 4 |
| **Enlace WAN** | `134.0.0.20/30` · ISP `134.0.0.21` · router `134.0.0.22` |
| **Túnel GRE/IPsec a HQ** | `172.16.255.12/30` |
| **DHCP** | Router local (`R-BAR`), que también cubre la VLAN 30. La VLAN 99 es de gestión con IP estática. |
| **Redundancia** | Dos switches de acceso interconectados por EtherChannel, con Rapid PVST+. Sin HSRP: el gateway es el router. |

## Direccionamiento por VLAN

| VLAN | Uso | Hosts +40 % | Subred | Máscara | Gateway | Broadcast |
| :--: | --- | :---: | --- | --- | --- | --- |
| 10 | Oficina general | 168 | `172.16.52.0/24` | `255.255.255.0` | `172.16.52.1` | `172.16.52.255` |
| 20 | Ventas | 84 | `172.16.53.0/25` | `255.255.255.128` | `172.16.53.1` | `172.16.53.127` |
| 30 | TI | 28 | `172.16.53.128/27` | `255.255.255.224` | `172.16.53.129` | `172.16.53.159` |
| 99 | Gestión | Reserva | `172.16.53.160/28` | `255.255.255.240` | `172.16.53.161` | `172.16.53.175` |

## Equipos y configuraciones

| Equipo | Rol | Configuración |
| --- | --- | --- |
| `R-BAR` | Router de sede · spoke GRE/IPsec | [R-BAR.md](../../configs/BAR/R-BAR.md) |
| `SW1-BAR` | Acceso · usuarios | [SW1-BAR.md](../../configs/BAR/SW1-BAR.md) |
| `SW2-BAR` | Acceso · usuarios | [SW2-BAR.md](../../configs/BAR/SW2-BAR.md) |

> [!NOTE]
> Esta sede se comunica con las demás a través de HQ (modelo *hub and spoke*).
