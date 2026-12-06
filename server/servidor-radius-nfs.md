<p align="center"><img src="../assets/sede-hq.svg" width="100%" alt="Servidores HQ"></p>

# Servidor RADIUS y NFS

[⬅ Inicio](../README.md) · [Índice de servidores](README.md)

| Dato | Valor |
| --- | --- |
| **IP** | `172.16.25.14` |
| **VLAN** | 60 · `172.16.25.0/27` |
| **Servicio** | AAA de equipos de red y archivos compartidos |
| **Paquete** | `freeradius + nfs-kernel-server` |
| **Puertos** | UDP 1812/1813 · TCP/UDP 2049, 111, 20048 |
| **Dominio** | `pnetlab.local` |

> [!IMPORTANT]
> Siguiendo la lámina VLSM, RADIUS y NFS comparten la IP `172.16.25.14`. El laboratorio PNETLab tiene hoy dos nodos separados (`SERVER-RADIUS` y `SERVER-NFS`): para respetar el VLSM deben unificarse en un solo nodo.

> [!WARNING]
> El secreto compartido RADIUS es un marcador (`<CLAVE_RADIUS>`). Debe ser idéntico en el servidor y en todos los equipos de red.

## Configuración

```text
Los perfiles de acceso a los equipos de red son admin (privilegio 15), operador (7) y auditor (1). El secreto
compartido debe ser el mismo en el servidor y en todos los equipos de red.
# /etc/freeradius/3.0/clients.conf
client equipos-red {
  ipaddr    = 172.16.0.0/16
  secret    = <CLAVE_RADIUS>
  shortname = equipos-red
  nas_type = cisco
}
client wan-publica {
  ipaddr    = 134.0.0.0/27
  secret    = <CLAVE_RADIUS>
  shortname = wan
}


                                                                                                                Pagina 10
# /etc/freeradius/3.0/users
admin     Cleartext-Password := "CAMBIAR-admin"
          Service-Type = NAS-Prompt-User, Cisco-AVPair = "shell:priv-lvl=15"
operador Cleartext-Password := "CAMBIAR-operador"
          Service-Type = NAS-Prompt-User, Cisco-AVPair = "shell:priv-lvl=7"
auditor   Cleartext-Password := "CAMBIAR-auditor"
          Service-Type = NAS-Prompt-User, Cisco-AVPair = "shell:priv-lvl=1"

# Verificar: freeradius -X (modo depuracion) y
# radtest admin CAMBIAR-admin 127.0.0.1 0 <CLAVE_RADIUS>

Configuracion en los equipos de red (routers y switches):
radius server SERVER-RADIUS
 address ipv4 172.16.25.14 auth-port 1812 acct-port 1813
 key <CLAVE_RADIUS>
! Prueba: test aaa group GRP-RADIUS admin CAMBIAR-admin new-code

4.6 NFS (nfs-kernel-server, 172.16.25.14)
# /etc/exports
/srv/nfs/respaldos 172.16.24.0/24(rw,sync,root_squash) 172.16.25.0/27(rw,sync,root_squash)
/srv/nfs/compartido 172.16.20.0/23(rw,sync,root_squash) 172.16.24.0/24(rw,sync,root_squash)
/srv/nfs/publico    172.16.0.0/16(ro,sync,root_squash)

# /etc/nfs.conf (o RPCMOUNTDOPTS en Debian): fijar mountd en el puerto 20048
#   [mountd] port = 20048
# Aplicar: exportfs -ra ; systemctl restart nfs-kernel-server
# Cliente: mount -t nfs 172.16.25.14:/srv/nfs/respaldos /mnt/respaldos
# Verificar: showmount -e 172.16.25.14 ; rpcinfo -p 172.16.25.14

El acceso queda limitado por subred: respaldos solo para TI (VLAN 50) y servidores; compartido para Administracion
(VLAN 30) y TI; publico es de solo lectura. Las ACL de seguridad deben permitir TCP/UDP 2049, 111 y 20048 hacia
172.16.25.14 solo desde esas subredes.
```
