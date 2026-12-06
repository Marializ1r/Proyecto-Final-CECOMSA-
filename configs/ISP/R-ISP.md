<p align="center"><img src="../../assets/sede-isp.svg" width="100%" alt="Proveedor de Internet (ISP)"></p>

# R-ISP

**Sede:** Proveedor de Internet (ISP) · **Rol:** Router ISP · simulación de Internet

[⬅ Volver a la sede](../../docs/sedes/ISP.md) · [Inicio](../../README.md)

> [!WARNING]
> Las contraseñas y claves compartidas se sustituyeron por marcadores (`<CLAVE_ADMIN>`, `<CLAVE_RADIUS>`). Defínelas en cada equipo antes de aplicar la configuración.

## 3. Seguridad

```text
enable
configure terminal
hostname R-ISP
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
