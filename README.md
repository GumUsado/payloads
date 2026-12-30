# PS5 Payloads

Catálogo de payloads para PS5, con el mismo formato que
[ps5-payloads-mirror](https://github.com/itsPLK/ps5-payloads-mirror).

URL del catálogo (requiere que el repositorio sea público):

```
https://raw.githubusercontent.com/GumUsado/payloads/main/payloads_v2.json
```

## Payloads disponibles

<!-- PAYLOADS_START -->
| Payload | Versión | Descripción | Actualizado | Fuente | Descarga |
| --- | --- | --- | --- | --- | --- |
| **LPZ Framegen** | `v2.0` | Frame generation (30 -> 60 FPS) for PPSA38500 01.002.001 on base PS5. PS5 Pro not supported | `2026-12-16` | [Fuente](https://github.com/Lilpez/LPZ-Framegen/releases) | [Descargar](https://github.com/Lilpez/LPZ-Framegen/releases/download/v2.0/lpz_framegen.elf) |
<!-- PAYLOADS_END -->

## Añadir un payload

Añade una entrada a `payloads` en `payloads_v2.json` y ejecuta el workflow
**Update payloads** (también se ejecuta solo cada día):

```json
{
  "id": "mi-payload",
  "name": "Mi Payload",
  "source": "https://github.com/autor/repo/releases",
  "description": "Qué hace",
  "category": "Games"
}
```

El workflow completa la versión, la fecha, el checksum y la URL, y guarda una copia
del archivo en la release `payloads-mirror`. No cambies el `id` una vez publicado.
Si la release tiene varios `.elf`/`.bin`, indica cuál con `asset_pattern` (regex).
