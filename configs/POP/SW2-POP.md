<p align="center"><img src="../../assets/sede-pop.svg" width="100%" alt="Puerto Plata (POP)"></p>

# SW2-POP

**Sede:** Puerto Plata (POP) · **Rol:** Acceso · usuarios

[⬅ Volver a la sede](../../docs/sedes/Puerto-Plata.md) · [Inicio](../../README.md)

> [!WARNING]
> Las contraseñas y claves compartidas se sustituyeron por marcadores (`<CLAVE_ADMIN>`, `<CLAVE_RADIUS>`). Defínelas en cada equipo antes de aplicar la configuración.

## 2. Conmutación, VLAN, SVI, STP y EtherChannel

```text
configure terminal
hostname SW2-POP
spanning-tree mode rapid-pvst
! Creación de VLANs con nombres
vlan 10
 name Oficina
vlan 20
 name Ventas
vlan 30
 name TI
vlan 99
 name Gestion
exit
! EtherChannel (LACP) entre SW2-POP y SW1-POP
interface range e0/1, e0/2
 channel-group 1 mode active
 no shutdown
exit
interface port-channel 1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,20,30,99
 exit
! Puerto de acceso para la VPC (VLAN 20 - Ventas)
interface e0/0
 switchport mode access
 switchport access vlan 20
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
exit
! Puerto de acceso para la VPC (VLAN 30 - TI)
interface e0/3
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
exit
! LA ROMANA
```

## 3. Seguridad

```text
enable
configure terminal
hostname SW2-POP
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
interface e0/0
 switchport mode access
 switchport port-security
 switchport port-security maximum 2
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
interface e0/3
 switchport mode access
 switchport port-security
 switchport port-security maximum 2
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
ip dhcp snooping
ip dhcp snooping vlan 10,20,30
ip arp inspection vlan 10,20,30
ip arp inspection validate src-mac dst-mac ip
interface port-channel 1
 ip dhcp snooping trust
 ip arp inspection trust
exit
end
write memory
```
