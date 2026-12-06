<p align="center"><img src="../../assets/sede-sti.svg" width="100%" alt="Santiago (STI)"></p>

# 🏙️ Santiago (STI)

[⬅ Volver al README](../../README.md)

**Sedes:** [🏛️ HQ](HQ-Santo-Domingo.md) · [🏙️ STI](Santiago.md) · [🌴 ROM](La-Romana.md) · [⛰️ POP](Puerto-Plata.md) · [🏖️ BAR](Barahona.md) · [🌐 ISP](ISP.md)

Segunda sede en tamaño. Cuenta con call center, voz, ventas, administración y TI, con distribución redundante propia.

## Ficha técnica

| Concepto | Detalle |
| --- | --- |
| **Router** | `R-STI` |
| **Área OSPF** | 1 |
| **Enlace WAN** | `134.0.0.8/30` · ISP `134.0.0.9` · router `134.0.0.10` |
| **Túnel GRE/IPsec a HQ** | `172.16.255.0/30` |
| **Enlaces internos** | `R-STI`–`DSW1-STI` `172.16.254.8/30` · `R-STI`–`DSW2-STI` `172.16.254.12/30` |
| **DHCP** | `DSW1-STI` y `DSW2-STI`: el pool de cada VLAN se divide a la mitad para que ambos den servicio. |
| **Redundancia** | Redundancia de capa 2 (EtherChannel y Rapid PVST+) y de capa 3 (HSRP entre `DSW1-STI` y `DSW2-STI`). |

## Direccionamiento por VLAN

| VLAN | Uso | Hosts +40 % | Subred | Máscara | Gateway | Broadcast |
| :--: | --- | :---: | --- | --- | --- | --- |
| 10 | Call center | 700 | `172.16.32.0/22` | `255.255.252.0` | `172.16.32.1` | `172.16.35.255` |
| 15 | Voz | 700 | `172.16.36.0/22` | `255.255.252.0` | `172.16.36.1` | `172.16.39.255` |
| 20 | Ventas | 560 | `172.16.40.0/22` | `255.255.252.0` | `172.16.40.1` | `172.16.43.255` |
| 30 | Administración | 280 | `172.16.44.0/23` | `255.255.254.0` | `172.16.44.1` | `172.16.45.255` |
| 40 | TI | 140 | `172.16.46.0/24` | `255.255.255.0` | `172.16.46.1` | `172.16.46.255` |
| 99 | Gestión | Reserva | `172.16.47.0/27` | `255.255.255.224` | `172.16.47.1` | `172.16.47.31` |

## Equipos y configuraciones

| Equipo | Rol | Configuración |
| --- | --- | --- |
| `R-STI` | Router de sede · spoke GRE/IPsec | [R-STI.md](../../configs/STI/R-STI.md) |
| `DSW1-STI` | Distribución L3 · HSRP | [DSW1-STI.md](../../configs/STI/DSW1-STI.md) |
| `DSW2-STI` | Distribución L3 · HSRP | [DSW2-STI.md](../../configs/STI/DSW2-STI.md) |
| `ASW-STI1` | Acceso · usuarios | [ASW-STI1.md](../../configs/STI/ASW-STI1.md) |
| `ASW-STI2` | Acceso · usuarios | [ASW-STI2.md](../../configs/STI/ASW-STI2.md) |
| `ASW-STI3` | Acceso · usuarios | [ASW-STI3.md](../../configs/STI/ASW-STI3.md) |
| `ASW-STI4` | Acceso · usuarios | [ASW-STI4.md](../../configs/STI/ASW-STI4.md) |

> [!NOTE]
> Esta sede se comunica con las demás a través de HQ (modelo *hub and spoke*).
