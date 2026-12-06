# Plantilla de seguridad

[⬅ Inicio](../README.md)

Base común: SSHv2, AAA local, ACL de administración y Port Security / DHCP Snooping / DAI para switches de acceso.

> [!WARNING]
> `<CLAVE_ADMIN>` es un marcador. Define la contraseña real en cada equipo.

```text
! ============================================================
! 1. SSHv2 + AAA LOCAL (CORREGIDO)
! ============================================================
configure terminal
ip domain-name cecomsa.local
crypto key generate rsa modulus 2048   ! Se genera aquí para poder activar SSH
username admin privilege 15 secret CLAVE_LOCAL_SEGURA
aaa new-model
aaa authentication login VTY local
ip ssh version 2
ip ssh time-out 60
ip ssh authentication-retries 3
! ACL de administración corregida (incluye TI y Gestión de HQ)
ip access-list standard ADMIN-SSH
 permit 172.16.24.0 0.0.0.255
 permit 172.16.25.64 0.0.0.63
 permit 172.16.47.0 0.0.0.31
 permit 172.16.49.160 0.0.0.15
 permit 172.16.51.160 0.0.0.15
 permit 172.16.53.160 0.0.0.15
 deny any log
exit
line vty 0 4
 login authentication VTY
 transport input ssh
 access-class ADMIN-SSH in
 exec-timeout 10 0
exit
end
write memory
! ============================================================
! 2. IP DE GESTIÓN DE SWITCHES DE ACCESO (IGUAL, ESTÁ PERFECTO)
! ============================================================
! (Mantén tu configuración original para los switches aquí)
! ============================================================
! 3 Y 4. ACL ENTRE VLAN (IGUAL, ESTÁ PERFECTO)
! ============================================================
! (Mantén tus ACLs USUARIOS-STI y USUARIOS-SUCURSAL aquí)
! ============================================================
! 5. PORT SECURITY + DHCP SNOOPING + DAI: ASW-STI1 A ASW-STI4
! ============================================================
configure terminal
ip dhcp snooping
ip dhcp snooping vlan 10,15,20,30,40
ip arp inspection vlan 10,15,20,30,40   !
interface range ethernet0/0, ethernet0/1
 ip dhcp snooping trust
 ip arp inspection trust
exit
interface ethernet0/2
 switchport mode access
 switchport port-security
 switchport port-security maximum 2
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
! ============================================================
! 6. PORT SECURITY + DHCP SNOOPING + DAI: SW1-ROM/POP/BAR
! ============================================================
configure terminal
ip dhcp snooping
ip dhcp snooping vlan 10,20,30
ip arp inspection vlan 10,20,30
interface ethernet0/0
 ip dhcp snooping trust
 ip arp inspection trust                 ! <--- AGREGADO DAI
exit
interface port-channel 1
 ip dhcp snooping trust
 ip arp inspection trust                 ! <--- AGREGADO DAI
exit
interface ethernet0/3
 switchport mode access
 switchport port-security
 switchport port-security maximum 2
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
! ============================================================
! 7. PORT SECURITY + DHCP SNOOPING + DAI: SW2-ROM/POP/BAR
! ============================================================
configure terminal
ip dhcp snooping
ip dhcp snooping vlan 10,20,30
ip arp inspection vlan 10,20,30
interface port-channel 1
 ip dhcp snooping trust
 ip arp inspection trust
exit
interface range ethernet0/0, ethernet0/3
 switchport mode access
 switchport port-security
 switchport port-security maximum 2
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
```
