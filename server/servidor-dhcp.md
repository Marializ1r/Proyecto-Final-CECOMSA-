<p align="center"><img src="../assets/sede-hq.svg" width="100%" alt="Servidores HQ"></p>

# Servidor DHCP

[⬅ Inicio](../README.md) · [Índice de servidores](README.md)

| Dato | Valor |
| --- | --- |
| **IP** | `172.16.25.11` |
| **VLAN** | 60 · `172.16.25.0/27` |
| **Servicio** | DHCP central del HQ |
| **Paquete** | `isc-dhcp-server` |
| **Puertos** | UDP 67 / 68 |
| **Dominio** | `pnetlab.local` |

## Configuración

```text
4.1.1 Servidor central del HQ (isc-dhcp-server, 172.16.25.11)
# /etc/dhcp/dhcpd.conf
authoritative;
default-lease-time 28800;
max-lease-time 86400;
option domain-name "pnetlab.local";
option domain-name-servers 172.16.25.10;
option ntp-servers 172.16.25.15;
option voip-tftp code 150 = ip-address;

subnet 172.16.25.0 netmask 255.255.255.224 { }                      # red propia del servidor (sin pool)

subnet 172.16.0.0 netmask 255.255.248.0 {               # VLAN 10 Call center
  range 172.16.0.10 172.16.7.254; option routers 172.16.0.1; }
subnet 172.16.8.0 netmask 255.255.248.0 {               # VLAN 15 Voz
  range 172.16.8.10 172.16.15.254; option routers 172.16.8.1;
  option voip-tftp 172.16.25.15; }
subnet 172.16.16.0 netmask 255.255.252.0 {              # VLAN 20 Ventas
  range 172.16.16.10 172.16.19.254; option routers 172.16.16.1; }
subnet 172.16.20.0 netmask 255.255.254.0 {              # VLAN 30 Administracion
  range 172.16.20.10 172.16.21.254; option routers 172.16.20.1; }
subnet 172.16.22.0 netmask 255.255.254.0 {              # VLAN 40 Gerencia / RR. HH.
  range 172.16.22.10 172.16.23.254; option routers 172.16.22.1; }
subnet 172.16.24.0 netmask 255.255.255.0 {              # VLAN 50 TI
  range 172.16.24.10 172.16.24.254; option routers 172.16.24.1; }

# /etc/default/isc-dhcp-server -> INTERFACESv4="eth0"
# Verificar: dhcpd -t -cf /etc/dhcp/dhcpd.conf ; systemctl restart isc-dhcp-server

4.1.2 Relay DHCP en DSW1-HQ y DSW2-HQ
interface range Vlan10 , Vlan15 , Vlan20 , Vlan30 , Vlan40 , Vlan50
 ip helper-address 172.16.25.11




                                                                                                            Pagina 7
4.1.3 Santiago: DSW1-STI (DSW2-STI usa el rango complementario de la tabla 3.2)
service dhcp
ip dhcp excluded-address 172.16.32.1 172.16.32.9
ip dhcp excluded-address 172.16.34.0 172.16.35.255
ip dhcp excluded-address 172.16.36.1 172.16.36.9
ip dhcp excluded-address 172.16.38.0 172.16.39.255
ip dhcp excluded-address 172.16.40.1 172.16.40.9
ip dhcp excluded-address 172.16.42.0 172.16.43.255
ip dhcp excluded-address 172.16.44.1 172.16.44.9
ip dhcp excluded-address 172.16.45.0 172.16.45.255
ip dhcp excluded-address 172.16.46.1 172.16.46.9
ip dhcp excluded-address 172.16.46.128 172.16.46.255
!
ip dhcp pool STI-V10-CALLCENTER
  network 172.16.32.0 255.255.252.0
  default-router 172.16.32.1
  dns-server 172.16.25.10
  domain-name pnetlab.local
  lease 0 8
ip dhcp pool STI-V15-VOZ
  network 172.16.36.0 255.255.252.0
  default-router 172.16.36.1
  dns-server 172.16.25.10
  domain-name pnetlab.local
  option 150 ip 172.16.25.15
  lease 0 8
! Repetir el patron para STI-V20 (172.16.40.0/22),
! STI-V30 (172.16.44.0/23) y STI-V40 (172.16.46.0/24)
! En DSW2-STI: excluir .1-.9 y la primera mitad de cada rango, p. ej.:
!    ip dhcp excluded-address 172.16.32.1 172.16.33.255  (V10)   y   172.16.35.255

4.1.4 Sedes pequenas: ejemplo en R-ROM (replicar en R-POP y R-BAR con sus subredes)
service dhcp
ip dhcp excluded-address 172.16.48.1 172.16.48.9
ip dhcp excluded-address 172.16.49.1 172.16.49.9
ip dhcp excluded-address 172.16.49.129 172.16.49.130
!
ip dhcp pool ROM-V10
  network 172.16.48.0 255.255.255.0
  default-router 172.16.48.1
  dns-server 172.16.25.10
  domain-name pnetlab.local
  lease 3
ip dhcp pool ROM-V20
  network 172.16.49.0 255.255.255.128
  default-router 172.16.49.1
  dns-server 172.16.25.10
  domain-name pnetlab.local
  lease 3
ip dhcp pool ROM-V30
  network 172.16.49.128 255.255.255.224
  default-router 172.16.49.129
  dns-server 172.16.25.10
  domain-name pnetlab.local
  lease 3
! Verificar: show ip dhcp binding ; show ip dhcp pool




                                                                                      Pagina 8
```
