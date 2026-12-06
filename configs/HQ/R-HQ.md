<p align="center"><img src="../../assets/sede-hq.svg" width="100%" alt="Santo Domingo (HQ)"></p>

# R-HQ

**Sede:** Santo Domingo (HQ) · **Rol:** Router de sede · hub GRE/IPsec · NAT

[⬅ Volver a la sede](../../docs/sedes/HQ-Santo-Domingo.md) · [Inicio](../../README.md)

> [!WARNING]
> Las contraseñas y claves compartidas se sustituyeron por marcadores (`<CLAVE_ADMIN>`, `<CLAVE_RADIUS>`). Defínelas en cada equipo antes de aplicar la configuración.

## 1. WAN y rutas

```text
configure terminal
interface Ethernet0/0
 ip address 172.16.254.1 255.255.255.252
 no shutdown
interface Ethernet0/1
 ip address 172.16.254.5 255.255.255.252
 no shutdown
interface Ethernet0/2
 ip address 134.0.0.2 255.255.255.248   ! IP WAN CORRECTA
 no shutdown
exit
ip route 0.0.0.0 0.0.0.0 134.0.0.1
end
write memory
```

## 3. Seguridad

```text
enable
configure terminal
hostname R-HQ
ip domain-name cecomsa.local
username randolf privilege 15 secret <CLAVE_ADMIN>
aaa new-model
aaa authentication login VTY local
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
