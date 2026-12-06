<p align="center"><img src="../../assets/sede-sti.svg" width="100%" alt="Santiago (STI)"></p>

# ASW-STI4

**Sede:** Santiago (STI) · **Rol:** Acceso · usuarios

[⬅ Volver a la sede](../../docs/sedes/Santiago.md) · [Inicio](../../README.md)

> [!WARNING]
> Las contraseñas y claves compartidas se sustituyeron por marcadores (`<CLAVE_ADMIN>`, `<CLAVE_RADIUS>`). Defínelas en cada equipo antes de aplicar la configuración.

## 2. Conmutación, VLAN, SVI, STP y EtherChannel

```text
configure terminal
hostname ASW-STI4
spanning-tree mode rapid-pvst
vlan 10,15,20,30,40,99,666,999
exit
interface range e0/0, e0/1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,99
 switchport nonegotiate
 no shutdown
exit
interface e0/2
 switchport mode access
 switchport access vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
exit
! PUERTO PLATA
```

## 3. Seguridad

```text
enable
configure terminal
hostname ASW-STI4
ip domain-name cecomsa.local
username randolf privilege 15 secret <CLAVE_ADMIN>
aaa new-model
aaa authentication login VTY group radius local
! radius-server host <IP_RADIUS> auth-port 1812 acct-port 1813 key <CLAVE_RADIUS>
crypto key generate rsa modulus 2048
ip ssh version 2
line vty 0 4
 login authentication VTY
 transport input ssh
exit
interface e0/2
 switchport mode access
 switchport port-security
 switchport port-security maximum 2
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
ip dhcp snooping
ip dhcp snooping vlan 20
ip arp inspection vlan 20
ip arp inspection validate src-mac dst-mac ip
interface e0/0
 ip dhcp snooping trust
 ip arp inspection trust
exit
interface e0/1
 ip dhcp snooping trust
 ip arp inspection trust
exit
end
write memory
```
