# Sale Partner Ref Display

## Übersicht

Kontextgesteuerte Kunden- und Produktanzeige in Verkauf und Abonnements.

- Autor: Moritz Kern
- Firma: Fischbacher GmbH + Co. KG
- Technischer Name: `sale_partner_ref_display`
- Version: `19.0.1.0.1`
- Lizenz: LGPL-3
- Abhängigkeiten: `sale`, `product`, `sale_subscription`

## Kundenanzeige

Das Feld `partner_id` zeigt bei gesetztem Kontext `show_ref_prefix=True`
`ref - name - city` (Ort nur, wenn vorhanden). Ohne Referenz wird die
Datensatz-ID verwendet. Die bestehende erweiterte Suche und die
Kundendomäne bleiben unverändert.

## Lieferadresse ohne übergeordneten Firmennamen

Die zusätzliche Ansicht `view_order_form_shipping_partner_hide_company`
erbt `sale.view_order_form` und setzt ausschließlich am Feld
`partner_shipping_id` den nativen Odoo-19-Kontextschlüssel
`partner_display_name_hide_company=True`.

Beispiel: Statt `Muster GmbH, Baustelle Nord` erscheint `Baustelle Nord`.

Der Standardkontext für Lieferadressen bleibt erhalten:

```python
{
    'default_type': 'delivery',
    'show_address': False,
    'show_vat': False,
    'default_parent_id': partner_id,
    'partner_display_name_hide_company': True,
}
```

Die Änderung betrifft die Feldanzeige und die Many2one-Auswahlnamen.
Sie verändert weder `name` noch `parent_id`, weder die gespeicherte
Lieferadresse noch die Zuordnung zum Kunden. Rechnungsadresse,
Kundenanzeige und PDF-Berichte werden nicht angepasst.
Die Standardbezeichnung für unbenannte Lieferkontakte bleibt erhalten.
Es ist kein zusätzlicher Python-Override erforderlich.

## Produktanzeige

- Anzeige als `default_code - name`.
- Suche nach interner Referenz und Name.
- Quick Create und „Erstellen und bearbeiten …“ in den angepassten
  Verkaufs- und Abonnementpositionen deaktiviert.
- Bestehende Anpassung der Positionsbezeichnung bleibt unverändert.

## Dateien

- `models/res_partner.py`: Kundenanzeige und erweiterte Suche.
- `models/product_product.py`: Produktvariantenanzeige und Suche.
- `models/product_template.py`: Produkttemplateanzeige und Suche.
- `models/sale_order.py`: Anpassung der Verkaufspositionen.
- `views/sale_order_views.xml`: bestehende Kunden- und Produktansichten.
- `views/sale_shipping_partner_views.xml`: Lieferadresse ohne Firmenpräfix.

Das Manifest bindet derzeit keine JavaScript-Dateien ein.

## Installation und Aktualisierung

1. Änderungen auf den Odoo-Server übernehmen.
2. Das Modul `sale_partner_ref_display` aktualisieren, damit Odoo die neue
   XML-Ansicht lädt. Ein bloßes Neuladen des Browsers reicht nicht aus.
3. Das Angebotsformular neu öffnen.

## Manuelle Prüfung nach dem Upgrade

1. Einen Kunden mit einer benannten untergeordneten Lieferadresse öffnen.
2. In einem Angebot diese Lieferadresse auswählen: Der übergeordnete
   Firmenname darf im Feld und in den Auswahlnamen nicht vorangestellt sein.
3. Speichern und erneut öffnen: Die Anzeige muss gleich bleiben.
4. Einen Lieferkontakt ohne Namen prüfen: Odoos Standardbezeichnung
   für den Adresstyp muss weiterhin sichtbar sein.
5. Kunden- und Rechnungsadressfeld prüfen: deren Anzeige bleibt unverändert.

Ein Laufzeittest in der produktiven Odoo-Datenbank ist durch die
Repository-Änderung allein nicht erfolgt.
