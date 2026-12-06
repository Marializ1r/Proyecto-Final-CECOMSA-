<p align="center"><img src="../../assets/sede-isp.svg" width="100%" alt="Proveedor de Internet (ISP)"></p>

# 🌐 Proveedor de Internet (ISP)

[⬅ Volver al README](../../README.md)

**Sedes:** [🏛️ HQ](HQ-Santo-Domingo.md) · [🏙️ STI](Santiago.md) · [🌴 ROM](La-Romana.md) · [⛰️ POP](Puerto-Plata.md) · [🏖️ BAR](Barahona.md) · [🌐 ISP](ISP.md)

Router que simula Internet. Conecta a las cinco sedes por enlaces públicos `134.0.0.0/27` y publica el *loopback* `8.8.8.8` para pruebas. No ejecuta OSPF empresarial.

## Ficha técnica

| Concepto | Detalle |
| --- | --- |
| **Router** | `R-ISP` |
| **Área OSPF** | — |
| **Loopback** | `8.8.8.8` |
| **Enlaces** | HQ `134.0.0.0/29` · STI `134.0.0.8/30` · ROM `134.0.0.12/30` · POP `134.0.0.16/30` · BAR `134.0.0.20/30` |
| **DHCP** | No aplica. |
| **Redundancia** | Sin redundancia propia; es el punto común de las cinco salidas WAN. |

## Equipos y configuraciones

| Equipo | Rol | Configuración |
| --- | --- | --- |
| `R-ISP` | Router ISP · simulación de Internet | [R-ISP.md](../../configs/ISP/R-ISP.md) |
