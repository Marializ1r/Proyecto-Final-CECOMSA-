<p align="center"><img src="../../assets/sede-pop.svg" width="100%" alt="Puerto Plata (POP)"></p>

# R-POP

**Sede:** Puerto Plata (POP) · **Rol:** Router de sede · spoke GRE/IPsec

[⬅ Volver a la sede](../../docs/sedes/Puerto-Plata.md) · [Inicio](../../README.md)

> [!WARNING]
> Las contraseñas y claves compartidas se sustituyeron por marcadores (`<CLAVE_ADMIN>`, `<CLAVE_RADIUS>`). Defínelas en cada equipo antes de aplicar la configuración.

## 1. WAN y rutas

```text
configure terminal
interface Ethernet0/0
 ip address 134.0.0.18 255.255.255.252
 no shutdown
interface Ethernet0/1
 no ip address
 no shutdown
interface Ethernet0/1.10
 encapsulation dot1Q 10
 ip address 172.16.50.1 255.255.255.0
interface Ethernet0/1.20
 encapsulation dot1Q 20
 ip address 172.16.51.1 255.255.255.128
interface Ethernet0/1.30
 encapsulation dot1Q 30
 ip address 172.16.51.129 255.255.255.224
interface Ethernet0/1.99
 encapsulation dot1Q 99 native
 ip address 172.16.51.161 255.255.255.240
exit
ip route 0.0.0.0 0.0.0.0 134.0.0.17
end
write memory
```

## 3. Seguridad

```text
enable
configure terminal
hostname R-POP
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
