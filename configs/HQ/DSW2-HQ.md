<p align="center"><img src="../../assets/sede-hq.svg" width="100%" alt="Santo Domingo (HQ)"></p>

# DSW2-HQ

**Sede:** Santo Domingo (HQ) · **Rol:** Distribución L3 · HSRP

[⬅ Volver a la sede](../../docs/sedes/HQ-Santo-Domingo.md) · [Inicio](../../README.md)

> [!WARNING]
> Las contraseñas y claves compartidas se sustituyeron por marcadores (`<CLAVE_ADMIN>`, `<CLAVE_RADIUS>`). Defínelas en cada equipo antes de aplicar la configuración.

## 2. Conmutación, VLAN, SVI, STP y EtherChannel

> [!NOTE]
> La configuración de conmutación de este equipo no está en la documentación fuente (*Configuraciones finales*). Agrégala aquí cuando esté validada.

## 3. Seguridad

```text
enable
configure terminal
hostname DSW2-HQ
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
! ip dhcp snooping vlan <VLANES_HQ>
! ip arp inspection vlan <VLANES_HQ>
! interface <UPLINK_DHCP>
!     ip dhcp snooping trust
! interface <UPLINK_DAI>
!     ip arp inspection trust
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
