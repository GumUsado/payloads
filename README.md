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
| **PatchDL** | `v0.3.22` | QUÉ ES: busca, descarga e instala las actualizaciones oficiales de los juegos de PS5 y PS4 instalados desde disco o PS Store. No descarga juegos ni actualiza el sistema. CÓMO SE USA: carga el payload y abre en el móvil o PC la dirección que muestra el aviso (http://IP-de-tu-PS5:12880). Elige un juego y pulsa Update; en Other versions puedes escoger otra versión. FW 1.00-14.42. AVISO: comprueba antes que tus mods funcionan con la versión nueva, y no uses "Update all" si quieres conservar alguna. | `2027-01-01` | [Fuente](https://github.com/knutwurst/ps5-patchdl/releases) | [Descargar](https://github.com/knutwurst/ps5-patchdl/releases/download/v0.3.22/patchdl_0.3.22.elf) |
| **FGNG** | `v1.0.1` | QUÉ ES: generación de fotogramas para GTA VI 01.002.001 y 01.003.001, en PS5 y PS5 Pro, FW hasta 14.42. Modos MOTION y FSR3. CÓMO SE USA: 1) Carga elfldr (puerto 9021). 2) Cierra el juego y espera un minuto. 3) Carga este payload una vez por arranque. 4) Abre el juego y ajústalo en Pausa > Settings > FGNG Settings. AVISO: no lo uses con otra versión de FGNG, LPZ Framegen, ViceTuner, ViceFX ni ps5-mvfg. Envía informes a sus autores (modelo, firmware, ajustes y registros); se apaga en Tools > Send Reports. En algunas consolas el juego se cierra al empezar, y en FW 14.42 puede no activarse con 01.003.001. | `2026-12-31` | [Fuente](https://github.com/Swordpdf/ps5-fgng/releases) | [Descargar](https://github.com/Swordpdf/ps5-fgng/releases/download/v1.0.1/ps5-fg-ng-1.0.1.elf) |
| **ProsperoSunshine** | `v1.0.0` | QUÉ ES: transmite la imagen, el sonido y el mando de la PS5 por la red local a un PC, móvil o navegador con Moonlight. Hasta 4K 60 FPS, según firmware y pantalla. CÓMO SE USA: 1) Carga el payload. 2) En Moonlight, añade la PS5 por su IP y empieza a emparejar: saldrá un PIN. 3) Escríbelo en la app ProsperoSunshine de la PS5, que se instala aparte (PPSA47989.zip, en Fuente); sin ella, mira "Pairing" en su README. Solo se empareja una vez. AVISO: probado por su autor en FW 13.00. Hay un caso de reinicio de la consola en 14.42. No uses el modo reposo ni PS VR mientras transmites. | `2026-12-29` | [Fuente](https://github.com/Darkatek7/ProsperoSunshine/releases) | [Descargar](https://github.com/Darkatek7/ProsperoSunshine/releases/download/v1.0.0/prospero_sunshine.elf) |
| **ps5debug-NG** | `1.3.5` | QUÉ ES: depurador que deja a otros programas leer y modificar la memoria de los juegos (trainers, trucos, menús). Por sí solo no añade nada visible. Lo necesitan algunos menús de mods, como Leonida Menu. CÓMO SE USA: cárgalo después de kstuff y antes del programa que lo use; espera al aviso de que está cargado. Los clientes de PC se conectan a la IP de la PS5, puerto 744. Sobrevive al modo reposo. FW 3.00-14.42. | `2026-12-27` | [Fuente](https://github.com/Pharaoh2k/ps5debug-NG/releases) | [Descargar](https://github.com/Pharaoh2k/ps5debug-NG/releases/download/1.3.5/ps5debug-NG_v1.3.5.elf) |
| **kstuff-ng (FW 1.00-13.60)** | `v1.06` | QUÉ ES: parches de kernel que permiten abrir juegos y apps FPKG y ejecutables FSELF. Es la base que necesitan muchos otros payloads. CÓMO SE USA: solo para firmware 13.60 o inferior. Cárgalo el primero tras el jailbreak y espera al aviso "FPKG patch installed successfully" antes de abrir un juego. No lo cargues junto con otro kstuff. AVISO: en 14.xx usa la versión "FW 14.xx"; el archivo no comprueba tu firmware. | `2026-12-26` | [Fuente](https://github.com/EchoStretch/kstuff-ng/releases) | [Descargar](https://github.com/EchoStretch/kstuff-ng/releases/download/v1.06/kstuff.elf) |
| **kstuff-ng (FW 14.00-14.42)** | `v1.06` | QUÉ ES: parches de kernel que permiten abrir juegos y apps FPKG y ejecutables FSELF. Es la base que necesitan muchos otros payloads. CÓMO SE USA: solo para firmware 14.00, 14.10, 14.20, 14.22, 14.23, 14.40 y 14.42. Cárgalo el primero tras el jailbreak y espera al aviso "FPKG patch installed successfully" antes de abrir un juego. No lo cargues junto con otro kstuff. AVISO: en 13.60 o inferior usa la otra versión; el archivo no comprueba tu firmware. | `2026-12-26` | [Fuente](https://github.com/EchoStretch/kstuff-ng/releases) | [Descargar](https://github.com/EchoStretch/kstuff-ng/releases/download/v1.06/kstuff-14xx.elf) |
| **kstuff-ng fastrace (FW 14.00-14.42)** | `v1.06-fastrace` | QUÉ ES: variante no oficial de kstuff-ng v1.06, hecha por funniman23, que busca instalar más rápido el parche FPKG en 14.xx. Hace lo mismo que kstuff-ng: permite abrir FPKG y FSELF. CÓMO SE USA: solo para firmware 14.00 a 14.42. Cárgalo el primero tras el jailbreak, EN LUGAR de kstuff-ng, nunca los dos, y espera al aviso "FPKG patch installed successfully". AVISO: su autor no ha medido la mejora en esta versión. Si falla, reinicia y usa kstuff-ng (FW 14.00-14.42). | `2026-12-26` | [Fuente](https://github.com/funniman23/kstuff-ng-fastrace/releases) | [Descargar](https://github.com/funniman23/kstuff-ng-fastrace/releases/download/v1.06-fastrace/kstuff-ng-fastrace-v1.06-14xx.elf) |
| **ViceTuner** | `v2.4.4` | QUÉ ES: generación de fotogramas y desbloqueo de FPS para GTA VI 01.000.000 a 01.003.001 (PPSA01547, PPSA29660 y PPSA38500), en PS5 y PS5 Pro. También ajusta resolución, FOV y colores. CÓMO SE USA: 1) Carga kstuff. 2) Con el juego cerrado, carga este payload. 3) Abre http://IP-de-tu-PS5:6160 en el móvil, activa Frame Generation y elige un ajuste. 4) Abre el juego. AVISO: en copias originales (disco o PS Store) no hay generación de fotogramas, solo en FSELF/dump. No lo uses junto con ViceFX, FGNG (ninguna versión) ni LPZ. | `2026-12-26` | [Fuente](https://github.com/HSgod/ViceTuner/releases) | [Descargar](https://github.com/HSgod/ViceTuner/releases/download/v2.4.4/ViceTuner_v2.4.4.elf) |
| **nanoDNS** | `0.4a` | QUÉ ES: servidor DNS que corre en la propia consola y bloquea los dominios de PlayStation (salvo unas excepciones) sin cortar el resto de internet. CÓMO SE USA: cárgalo después de kstuff y pon 127.0.0.1 como DNS primario en los ajustes de red de la PS5. Hay que cargarlo en cada arranque: si no está activo, ese DNS no responde. Los dominios se cambian en /data/nanodns/nanodns.ini, que se crea solo la primera vez. FW 1.00-14.42. | `2026-12-24` | [Fuente](https://github.com/drakmor/nanoDNS/releases) | [Descargar](https://github.com/drakmor/nanoDNS/releases/download/0.4a/nanodns.elf) |
| **ViceFX** | `v1.1.2` | QUÉ ES: generación de fotogramas y escalado FSR4 para GTA VI 01.003.001 (PPSA01547 y PPSA38500) y 01.002.001 (solo PPSA38500), en PS5 y PS5 Pro. CÓMO SE USA: 1) Carga kstuff y elfldr (puerto 9021). 2) Con el juego cerrado, carga este payload una vez por arranque de la consola. 3) Abre el juego. 4) Menú: L1+R1+panel táctil. Los efectos de lentes necesitan un archivo aparte (ver Fuente). AVISO: en algunas consolas con 14.10 el juego se cierra al empezar a generar fotogramas. No lo uses junto con ViceTuner, FGNG (ninguna versión) ni LPZ. | `2026-12-24` | [Fuente](https://github.com/windystrife/ps5-vicefx/releases) | [Descargar](https://github.com/windystrife/ps5-vicefx/releases/download/v1.1.2/ps5-vicefx-1.1.2.elf) |
| **FGNG para GTA VI 01.003.001 (no oficial)** | `v1.0.0-lsfg4` | QUÉ ES: versión no oficial de FGNG, generación de fotogramas para GTA VI 01.003.001 (PPSA01547 y PPSA38500) y 01.002.001 (PPSA38500). CÓMO SE USA: 1) Carga kstuff y elfldr. 2) Con el juego cerrado, carga este payload. 3) Abre el juego. 4) En Pausa > Settings > FGNG Settings elige MOTION o FSR3. El modo LOSSLESS necesita además un archivo lsfg4.ngp creado en PC con tu copia de Lossless Scaling. AVISO: probado solo en PS5 Slim, FW 13.40, PPSA01547. No lo uses junto con FGNG, LPZ Framegen, ViceTuner ni ViceFX. | `2026-12-23` | [Fuente](https://github.com/johnnybarroso/ps5-fgng-gta6-ppsa01547/releases) | [Descargar](https://github.com/johnnybarroso/ps5-fgng-gta6-ppsa01547/releases/download/v1.0.0-lsfg4/FGNG-GTA6-PPSA01547-01.003.001-LSFG4.elf) |
| **LPZ Framegen** | `v2.0` | QUÉ ES: generación de fotogramas para PPSA38500 versión 01.002.001, solo en PS5 base (no Pro). Pasa el juego de 30 a 60 FPS. CÓMO SE USA: carga primero kstuff y elfldr (puerto 9021), después este payload y por último abre el juego. Menú: mantén L1+R1+Derecha, o abre http://IP-de-tu-PS5:7979 en el móvil. Activar o desactivar: mantén L1+R1+Izquierda. AVISO: no lo uses junto con FGNG (ninguna versión), ViceTuner, ViceFX ni con otros parches de FPS o resolución. | `2026-12-16` | [Fuente](https://github.com/Lilpez/LPZ-Framegen/releases) | [Descargar](https://github.com/Lilpez/LPZ-Framegen/releases/download/v2.0/lpz_framegen.elf) |
| **TabShifter** | `v1.4.0` | QUÉ ES: mueve apps y juegos entre las pestañas Juegos y Multimedia, y oculta iconos de PlayStation. CÓMO SE USA: 1) Carga el payload. 2) Abre http://IP-de-tu-PS5:9095 en el móvil o PC, o el icono TS de Multimedia. 3) Busca la app, elige Media o Games y pulsa "Apply & Reload PS5 UI". FW 5.00-13.60; su autor no indica soporte para 14.xx. AVISO: modifica las bases de datos del menú; hace una copia la primera vez y se recupera con "Restore DB Backup". No muevas ni ocultes la app con la que haces el jailbreak: hay usuarios que dejaron de poder abrirla. | `2026-11-13` | [Fuente](https://github.com/xvvulcanvx/PS5-TabShifter/releases) | [Descargar](https://github.com/xvvulcanvx/PS5-TabShifter/releases/download/v1.4.0/TabShifter.elf) |
<!-- PAYLOADS_END -->

## Regla: solo enlaces externos

Todos los payloads deben apuntar a la release del GitHub de su autor. Este repositorio no
guarda binarios: si un payload necesitara una copia alojada aquí (por ejemplo, porque solo se
publica dentro de un `.zip`), no se añade.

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

El workflow completa la versión, la fecha, el checksum y la URL. No cambies el `id` una vez publicado.
Si la release tiene varios `.elf`/`.bin`, indica cuál con `asset_pattern` (regex).
La descripción admite hasta 1023 bytes en Payload Manager.
