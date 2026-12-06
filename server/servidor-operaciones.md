<p align="center"><img src="../assets/sede-hq.svg" width="100%" alt="Servidores HQ"></p>

# Servidor de operaciones

[⬅ Inicio](../README.md) · [Índice de servidores](README.md)

| Dato | Valor |
| --- | --- |
| **IP** | `172.16.25.15` |
| **VLAN** | 60 · `172.16.25.0/27` |
| **Servicio** | NTP, Syslog, SNMP y TFTP |
| **Paquete** | `chrony · rsyslog · snmp/Zabbix · tftpd-hpa` |
| **Puertos** | UDP 123 · UDP 514 · UDP 161/162 · UDP 69 |
| **Dominio** | `pnetlab.local` |

## Configuración

```text
NTP (chrony)
# /etc/chrony/chrony.conf (servidor)
pool pool.ntp.org iburst          # si hay salida a Internet
local stratum 10                  # sigue sirviendo hora aunque no haya Internet
allow 172.16.0.0/16
# Verificar: chronyc sources ; chronyc clients

# Clientes Cisco
clock timezone AST -4
ntp server 172.16.25.15 prefer
service timestamps log datetime msec localtime
! Verificar: show ntp status ; show ntp associations




                                                                                                           Pagina 11
Syslog (rsyslog)
# /etc/rsyslog.d/10-remoto.conf (servidor)
module(load="imudp")
input(type="imudp" port="514")
template(name="PorEquipo" type="string"
  string="/var/log/remoto/%HOSTNAME%/%$YEAR%-%$MONTH%-%$DAY%.log")
if $fromhost-ip startswith '172.16.' then ?PorEquipo
& stop

# Clientes Cisco
logging host 172.16.25.15
logging trap informational
logging source-interface Vlan99
! Verificar: show logging ; en el servidor: tail -f /var/log/remoto/<equipo>/<fecha>.log

SNMP (monitoreo con Zabbix o similar)
# Clientes Cisco (SNMPv3 con autenticacion y cifrado)
snmp-server group GRP-MON v3 priv
snmp-server user monitorV3 GRP-MON v3 auth sha CAMBIAR-auth priv aes 128 CAMBIAR-priv
snmp-server host 172.16.25.15 version 3 priv monitorV3
snmp-server enable traps
snmp-server location HQ-Santo-Domingo
! Alternativa (v2c): snmp-server community CORP-RO RO

# Prueba desde el servidor
snmpwalk -v3 -l authPriv -u monitorV3 -a SHA -A CAMBIAR-auth \
  -x AES -X CAMBIAR-priv 172.16.25.2 sysName

TFTP (tftpd-hpa) y respaldo de configuraciones
# /etc/default/tftpd-hpa
TFTP_USERNAME="tftp"
TFTP_DIRECTORY="/srv/tftp"
TFTP_ADDRESS=":69"
TFTP_OPTIONS="--secure --create"
# mkdir -p /srv/tftp/backups ; chown -R tftp:tftp /srv/tftp ; systemctl restart tftpd-hpa

# Respaldo manual desde el equipo
copy running-config tftp://172.16.25.15/backups/R-HQ-confg
# Respaldo automatico diario
archive
 path tftp://172.16.25.15/backups/$h-
 write-memory
 time-period 1440
```
