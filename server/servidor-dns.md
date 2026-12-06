<p align="center"><img src="../assets/sede-hq.svg" width="100%" alt="Servidores HQ"></p>

# Servidor DNS

[⬅ Inicio](../README.md) · [Índice de servidores](README.md)

| Dato | Valor |
| --- | --- |
| **IP** | `172.16.25.10` |
| **VLAN** | 60 · `172.16.25.0/27` |
| **Servicio** | DNS del dominio `pnetlab.local` |
| **Paquete** | `bind9` |
| **Puertos** | UDP y TCP 53 |
| **Dominio** | `pnetlab.local` |

## Configuración

```text
# /etc/bind/named.conf.options
options {
   directory "/var/cache/bind";
   listen-on { 172.16.25.10; 127.0.0.1; };
   allow-query { 172.16.0.0/16; localhost; };
   allow-recursion { 172.16.0.0/16; localhost; };
   forwarders { 8.8.8.8; };                 // loopback de R-ISP
   allow-transfer { none; };
   dnssec-validation no;
};

# /etc/bind/named.conf.local
zone "pnetlab.local" { type master; file "/etc/bind/db.pnetlab.local"; };
zone "25.16.172.in-addr.arpa" { type master; file "/etc/bind/db.172.16.25"; };

# /etc/bind/db.pnetlab.local
$TTL 3600
@     IN SOA dns.pnetlab.local. admin.pnetlab.local. ( 2026120401 3600 900 604800 3600 )
@     IN NS dns.pnetlab.local.
@     IN MX 10 mail.pnetlab.local.
dhcp IN A 172.16.25.11
dns   IN A 172.16.25.10
web   IN A 172.16.25.12
mail IN A 172.16.25.13
radius IN A 172.16.25.14
ops   IN A 172.16.25.15
nfs   IN A 172.16.25.14
gw-srv IN A 172.16.25.1
dsw1-hq IN A 172.16.25.2
dsw2-hq IN A 172.16.25.3
ns1   IN CNAME dns
www   IN CNAME web
ntp   IN CNAME ops
syslog IN CNAME ops
snmp IN CNAME ops
tftp IN CNAME ops

# /etc/bind/db.172.16.25
$TTL 3600
@ IN SOA dns.pnetlab.local. admin.pnetlab.local. ( 2026120401 3600 900 604800 3600 )
@ IN NS dns.pnetlab.local.
1 IN PTR gw-srv.pnetlab.local.
2 IN PTR dsw1-hq.pnetlab.local.
3 IN PTR dsw2-hq.pnetlab.local.
10 IN PTR dns.pnetlab.local.
11 IN PTR dhcp.pnetlab.local.
12 IN PTR web.pnetlab.local.
13 IN PTR mail.pnetlab.local.
14 IN PTR radius.pnetlab.local.   ; también nfs.pnetlab.local
15 IN PTR ops.pnetlab.local.

# Verificar: named-checkconf ; named-checkzone pnetlab.local /etc/bind/db.pnetlab.local
#            dig @172.16.25.10 www.pnetlab.local ; dig @172.16.25.10 -x 172.16.25.13




                                                                                           Pagina 9
```
