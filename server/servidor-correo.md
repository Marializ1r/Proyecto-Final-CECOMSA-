<p align="center"><img src="../assets/sede-hq.svg" width="100%" alt="Servidores HQ"></p>

# Servidor de correo

[⬅ Inicio](../README.md) · [Índice de servidores](README.md)

| Dato | Valor |
| --- | --- |
| **IP** | `172.16.25.13` |
| **VLAN** | 60 · `172.16.25.0/27` |
| **Servicio** | Correo interno |
| **Paquete** | `postfix + dovecot` |
| **Puertos** | TCP 25, 587, 110, 143, 993 |
| **Dominio** | `pnetlab.local` |

## Configuración

```text
# /etc/postfix/main.cf
myhostname = mail.pnetlab.local
mydomain = pnetlab.local
myorigin = $mydomain
inet_interfaces = all
mydestination = $myhostname, $mydomain, localhost
mynetworks = 127.0.0.0/8 172.16.0.0/16
home_mailbox = Maildir/
smtpd_sasl_type = dovecot
smtpd_sasl_path = private/auth
smtpd_sasl_auth_enable = yes
smtpd_relay_restrictions = permit_mynetworks permit_sasl_authenticated
                          reject_unauth_destination

# /etc/dovecot/dovecot.conf (y conf.d)
protocols = imap pop3
mail_location = maildir:~/Maildir
# poner "no" solo si no se dispone de certificado
disable_plaintext_auth = yes
# Usuarios de prueba: adduser ventas1 ; adduser admin1
# Verificar: telnet 172.16.25.13 25 ; doveadm auth test ventas1
```
