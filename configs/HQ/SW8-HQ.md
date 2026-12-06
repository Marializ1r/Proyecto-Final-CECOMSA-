<p align="center"><img src="../../assets/sede-hq.svg" width="100%" alt="Santo Domingo (HQ)"></p>

# SW8-HQ

**Sede:** Santo Domingo (HQ) · **Rol:** Acceso · servidores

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
hostname SW8-HQ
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
interface e0/3
 switchport mode access
 switchport port-security
 switchport port-security maximum 2
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
interface e1/0
 switchport mode access
 switchport port-security
 switchport port-security maximum 2
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
interface e1/1
 switchport mode access
 switchport port-security
 switchport port-security maximum 2
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
interface e1/2
 switchport mode access
 switchport port-security
 switchport port-security maximum 2
 switchport port-security mac-address sticky
 switchport port-security violation restrict
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
! ip dhcp snooping vlan <VLANES_HQ>
! ip arp inspection vlan <VLANES_HQ>
! interface <UPLINK_DHCP>
!     ip dhcp snooping trust
! interface <UPLINK_DAI>
!     ip arp inspection trust
end
write memory
```
