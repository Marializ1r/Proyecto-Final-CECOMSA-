<p align="center"><img src="../../assets/sede-sti.svg" width="100%" alt="Santiago (STI)"></p>

# R-STI

**Sede:** Santiago (STI) · **Rol:** Router de sede · spoke GRE/IPsec

[⬅ Volver a la sede](../../docs/sedes/Santiago.md) · [Inicio](../../README.md)

> [!WARNING]
> Las contraseñas y claves compartidas se sustituyeron por marcadores (`<CLAVE_ADMIN>`, `<CLAVE_RADIUS>`). Defínelas en cada equipo antes de aplicar la configuración.

## 1. WAN y rutas

```text
configure terminal
interface Ethernet0/0
 ip address 134.0.0.10 255.255.255.252 ! IP WAN CORREGIDA
 no shutdown
interface Ethernet0/1
 ip address 172.16.254.13 255.255.255.252
 no shutdown
interface Ethernet0/2
 ip address 172.16.254.9 255.255.255.252
 no shutdown
exit
ip route 0.0.0.0 0.0.0.0 134.0.0.9
end
write memory
```

## 3. Seguridad

```text
enable
configure terminal
hostname R-STI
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
end
write memory
```
