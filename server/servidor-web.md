<p align="center"><img src="../assets/sede-hq.svg" width="100%" alt="Servidores HQ"></p>

# Servidor web

[⬅ Inicio](../README.md) · [Índice de servidores](README.md)

| Dato | Valor |
| --- | --- |
| **IP** | `172.16.25.12` |
| **VLAN** | 60 · `172.16.25.0/27` |
| **Servicio** | Portal web corporativo |
| **Paquete** | `nginx` |
| **Puertos** | TCP 80 y 443 |
| **Dominio** | `pnetlab.local` |

> [!NOTE]
> Publicado hacia Internet mediante NAT estático: `134.0.0.3` ↔ `172.16.25.12`.

## Configuración

```text
# /etc/nginx/sites-available/portal
server {
  listen 80;
  server_name web.pnetlab.local www.pnetlab.local;
  return 301 https://$host$request_uri;
}
server {
  listen 443 ssl;
  server_name web.pnetlab.local www.pnetlab.local;
  ssl_certificate     /etc/ssl/portal/web.crt;     # certificado autofirmado
  ssl_certificate_key /etc/ssl/portal/web.key;
  root /var/www/portal;
  index index.html;
  server_tokens off;
  access_log /var/log/nginx/portal.access.log;
}
# Certificado:
# openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
#   -keyout web.key -out web.crt -subj "/CN=web.pnetlab.local"
# Verificar: nginx -t ; curl -kI https://web.pnetlab.local
```
