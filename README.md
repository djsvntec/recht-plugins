# recht-plugins

Persönliche Auswahl von Claude-Plugins zum deutschen Recht. Alle Inhalte stammen aus
**[Klotzkette German Legal Skills](https://github.com/Klotzkette/claude-fuer-deutsches-recht)**
von Klotzkette und stehen unter `Apache-2.0 OR MIT` (siehe `LICENSE`, `LICENSE-APACHE`,
`LICENSE-MIT` und `NOTICE`). Dieses Repository verändert die Plugins nicht, es übernimmt sie nur.

Das vollständige Original ist für die Repository-Synchronisierung in Claude zu groß.
Deshalb liegen hier nur die Plugins aus `plugins.txt`.

## Enthaltene Plugins

- fachanwalt-urheber-medienrecht
- fachanwalt-miet-wohnungseigentumsrecht
- solo-selbststaendige-praxis
- datenschutzrecht
- fachanwalt-gewerblicher-rechtsschutz
- agb-recht-pruefer

## Aktualisierung

Eine GitHub Action (`.github/workflows/sync.yml`) holt täglich um 03:17 UTC den aktuellen Stand
der Plugins aus dem Original und speichert Änderungen hier. Claude übernimmt sie über
„Automatisch synchronisieren“.

Ein Plugin hinzufügen oder entfernen: `plugins.txt` bearbeiten. Die Action läuft danach
automatisch und passt die Sammlung an.

## Hinweis

Die Plugins helfen beim Verstehen und Vorbereiten rechtlicher Fragen. Sie ersetzen keine
anwaltliche Beratung.
