# Device Dashboard

Device Dashboard ist eine Home-Assistant-Custom-Integration, die aus den registrierten Geräten automatisch ein Lovelace-Dashboard erzeugt.

## Version

Aktuelle Version: `0.5.0`

Getestet mit Home Assistant `2026.7.2`.

## Funktionen

- Automatische Erkennung registrierter Geräte und ihrer Entities
- Gruppierung nach Hersteller, Bereich, Modell oder ohne Gruppierung
- Sortierung nach Name oder Domain
- Sections- und Masonry-Layout
- Kartenstile `auto`, `tile` und `entities`
- Spezialisierte Karten für Klima, Kamera und Medienwiedergabe
- Automatisch erzeugtes Storage-Dashboard in der Seitenleiste
- YAML-Export als Alternative
- Option zum Ausblenden von Updates
- Option zum Ausblenden versteckter Entities
- Service zum manuellen Regenerieren

## Installation

Kopiere den Ordner `custom_components/device_dashboard` in dein Home-Assistant-Konfigurationsverzeichnis:

```text
/config/custom_components/device_dashboard