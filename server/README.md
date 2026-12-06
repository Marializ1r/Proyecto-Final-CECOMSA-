<p align="center"><img src="../assets/sede-hq.svg" width="100%" alt="Servidores"></p>

# Servidores y servicios

[⬅ Inicio](../README.md)

Centro de datos virtualizado en la **VLAN 60 de HQ** (`172.16.25.0/27`). Gateway HSRP `172.16.25.1` · `DSW1-HQ` `.2` · `DSW2-HQ` `.3`. Dominio `pnetlab.local`.

| Servidor | IP | Servicio | Documento |
| --- | --- | --- | --- |
| `SERVER-DNS` | `172.16.25.10` | DNS (bind9) | [servidor-dns.md](servidor-dns.md) |
| `SERVER-DHCP` | `172.16.25.11` | DHCP (isc-dhcp-server) | [servidor-dhcp.md](servidor-dhcp.md) |
| `SERVER-WEB` | `172.16.25.12` | Web (nginx) | [servidor-web.md](servidor-web.md) |
| `SERVER-CORREO` | `172.16.25.13` | Correo (postfix + dovecot) | [servidor-correo.md](servidor-correo.md) |
| `SERVER-RADIUS` / NFS | `172.16.25.14` | AAA y archivos compartidos | [servidor-radius-nfs.md](servidor-radius-nfs.md) |
| `SERVER-OPERACIONES` | `172.16.25.15` | NTP, Syslog, SNMP, TFTP | [servidor-operaciones.md](servidor-operaciones.md) |

Además: [Política QoS para la voz](qos-voz.md).
