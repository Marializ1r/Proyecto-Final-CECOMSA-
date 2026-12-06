<p align="center"><img src="../../assets/sede-sti.svg" width="100%" alt="Santiago (STI)"></p>

# DSW2-STI

**Sede:** Santiago (STI) · **Rol:** Distribución L3 · HSRP

[⬅ Volver a la sede](../../docs/sedes/Santiago.md) · [Inicio](../../README.md)

> [!WARNING]
> Las contraseñas y claves compartidas se sustituyeron por marcadores (`<CLAVE_ADMIN>`, `<CLAVE_RADIUS>`). Defínelas en cada equipo antes de aplicar la configuración.

## 2. Conmutación, VLAN, SVI, STP y EtherChannel

```text
configure terminal
hostname DSW2-STI
spanning-tree mode rapid-pvst
ip routing
vlan 10
 name Call_Center
vlan 15
 name Voz
vlan 20
 name Ventas
vlan 30
 name Administracion
vlan 40
 name TI
vlan 99
 name Gestion
vlan 666
 name Estacionamiento
vlan 999
 name Nativa
exit
spanning-tree vlan 15,20,40 root primary
spanning-tree vlan 10,30,99 root secondary
interface range e0/1, e0/2
 channel-group 1 mode active
 no shutdown
exit
interface port-channel 1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,99
 switchport nonegotiate
exit
interface range e0/3, e1/0, e1/1, e1/2
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,99
 switchport nonegotiate
exit
interface e0/0
 no switchport
 ip address 172.16.254.14 255.255.255.252
 no shutdown
exit
interface vlan 10
 ip address 172.16.32.3 255.255.252.0
 standby version 2
 standby 10 ip 172.16.32.1
 standby 10 priority 100
 standby 10 preempt
 no shutdown
exit
interface vlan 15
 ip address 172.16.36.3 255.255.252.0
 standby version 2
 standby 15 ip 172.16.36.1
 standby 15 priority 110
 standby 15 preempt
 no shutdown
exit
interface vlan 20
 ip address 172.16.40.3 255.255.252.0
 standby version 2
 standby 20 ip 172.16.40.1
 standby 20 priority 110
 standby 20 preempt
 no shutdown
exit
interface vlan 30
 ip address 172.16.44.3 255.255.254.0
 standby version 2
 standby 30 ip 172.16.44.1
 standby 30 priority 100
 standby 30 preempt
 no shutdown
exit
interface vlan 40
 ip address 172.16.46.3 255.255.255.0
 standby version 2
 standby 40 ip 172.16.46.1
 standby 40 priority 110
 standby 40 preempt
 no shutdown
exit
interface vlan 99
 ip address 172.16.47.3 255.255.255.224
 standby version 2
 standby 99 ip 172.16.47.1
 standby 99 priority 100
 standby 99 preempt
 no shutdown
exit
! Puertos sin usar (Estacionamiento)
interface range e1/3, e2/1, e2/2, e2/3
 switchport mode access
 switchport access vlan 666
 shutdown
exit
! SWITCHES DE ACCESO STI
```

## 3. Seguridad

```text
enable
configure terminal
hostname DSW2-STI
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
! ACL por definir con la política de flujos
! ip access-list extended ACL_INTERVLAN
! permit <PROTOCOLO> <SUBRED_ORIGEN> <WILDCARD_ORIGEN> host <IP_DESTINO> eq
<PUERTO>
! deny ip <SUBRED_ORIGEN> <WILDCARD_ORIGEN> <SUBRED_DESTINO> <WILDCARD_DESTINO>
! permit ip <SUBRED_ORIGEN> <WILDCARD_ORIGEN> any
! interface <SVI_O_SUBINTERFAZ>
!     ip access-group ACL_INTERVLAN in
end
write memory
```
