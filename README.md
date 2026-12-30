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
| **ps5debug-NG** | `1.3.5` | QUÉ ES: depurador que deja a otros programas leer y modificar la memoria de los juegos (trainers, trucos, menús). Por sí solo no añade nada visible. Leonida Menu lo necesita. CÓMO SE USA: cárgalo después de kstuff y antes del programa que lo use; espera al aviso de que está cargado. Los clientes de PC se conectan a la IP de la PS5, puerto 744. Sobrevive al modo reposo. FW 3.00-14.42. | `2026-12-27` | [Fuente](https://github.com/Pharaoh2k/ps5debug-NG/releases) | [Descargar](https://github.com/Pharaoh2k/ps5debug-NG/releases/download/1.3.5/ps5debug-NG_v1.3.5.elf) |
| **kstuff-ng (FW 1.00-13.60)** | `v1.06` | QUÉ ES: parches de kernel que permiten abrir juegos y apps FPKG y ejecutables FSELF. Es la base que necesitan muchos otros payloads. CÓMO SE USA: solo para firmware 13.60 o inferior. Cárgalo el primero tras el jailbreak y espera al aviso "FPKG patch installed successfully" antes de abrir un juego. No lo cargues junto con otro kstuff. AVISO: en 14.xx usa la versión "FW 14.xx"; el archivo no comprueba tu firmware. | `2026-12-26` | [Fuente](https://github.com/EchoStretch/kstuff-ng/releases) | [Descargar](https://github.com/EchoStretch/kstuff-ng/releases/download/v1.06/kstuff.elf) |
| **kstuff-ng (FW 14.00-14.42)** | `v1.06` | QUÉ ES: parches de kernel que permiten abrir juegos y apps FPKG y ejecutables FSELF. Es la base que necesitan muchos otros payloads. CÓMO SE USA: solo para firmware 14.00, 14.10, 14.20, 14.22, 14.23, 14.40 y 14.42. Cárgalo el primero tras el jailbreak y espera al aviso "FPKG patch installed successfully" antes de abrir un juego. No lo cargues junto con otro kstuff. AVISO: en 13.60 o inferior usa la otra versión; el archivo no comprueba tu firmware. | `2026-12-26` | [Fuente](https://github.com/EchoStretch/kstuff-ng/releases) | [Descargar](https://github.com/EchoStretch/kstuff-ng/releases/download/v1.06/kstuff-14xx.elf) |
| **nanoDNS** | `0.4a` | QUÉ ES: servidor DNS que corre en la propia consola y bloquea los dominios de PlayStation (salvo unas excepciones) sin cortar el resto de internet. CÓMO SE USA: cárgalo después de kstuff y pon 127.0.0.1 como DNS primario en los ajustes de red de la PS5. Hay que cargarlo en cada arranque: si no está activo, ese DNS no responde. Los dominios se cambian en /data/nanodns/nanodns.ini, que se crea solo la primera vez. FW 1.00-14.42. | `2026-12-24` | [Fuente](https://github.com/drakmor/nanoDNS/releases) | [Descargar](https://github.com/drakmor/nanoDNS/releases/download/0.4a/nanodns.elf) |
| **FGNG** | `v1.0.0` | QUÉ ES: generación de fotogramas para PPSA38500 versión 01.002.001, en PS5 y PS5 Pro. 30 a 60 FPS en pantallas de 60 Hz; 40 o 60 a 120 FPS en pantallas de 120 Hz. CÓMO SE USA: con el juego cerrado, carga el payload (necesita elfldr en el puerto 9021) y después abre el juego. Se ajusta en Pausa > Settings > FGNG Settings. Se carga una vez por arranque de la consola. AVISO: no lo uses junto con LPZ Framegen ni ps5-mvfg; elige solo uno. | `2026-12-19` | [Fuente](https://github.com/Swordpdf/ps5-fgng/releases) | [Descargar](https://github.com/Swordpdf/ps5-fgng/releases/download/v1.0.0/ps5-fg-ng-1.0.0.elf) |
| **LPZ Framegen** | `v2.0` | QUÉ ES: generación de fotogramas para PPSA38500 versión 01.002.001, solo en PS5 base (no Pro). Pasa el juego de 30 a 60 FPS. CÓMO SE USA: carga primero kstuff y elfldr (puerto 9021), después este payload y por último abre el juego. Menú: mantén L1+R1+Derecha, o abre http://IP-de-tu-PS5:7979 en el móvil. Activar o desactivar: mantén L1+R1+Izquierda. AVISO: no lo uses junto con FGNG ni con otros parches de FPS o resolución. | `2026-12-16` | [Fuente](https://github.com/Lilpez/LPZ-Framegen/releases) | [Descargar](https://github.com/Lilpez/LPZ-Framegen/releases/download/v2.0/lpz_framegen.elf) |
<!-- PAYLOADS_END -->

## Añadir un payload

Añade una entrada a `payloads` en `payloads_v2.json` en `main`. El workflow
**Update payloads** se ejecuta con ese cambio y además cada día:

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
Si el `.elf` va dentro de un `.zip`, añade `extract_file` (regex de su ruta en el zip).
La descripción admite hasta 1023 bytes en Payload Manager.
