# Verkauf: Ansprechpartner (sale_contact_person)

**Autor:** Moritz Kern · **Firma:** Fischbacher GmbH + Co. KG · **Version:** Odoo 19.0 · **Lizenz:** LGPL-3

## Funktionen
- Neues Feld **Ansprechpartner** (`partner_contact_id`) in `sale.order`, direkt unter dem Kunden.
- Auswahl nur aus Unterkontakten des Kunden mit `type = contact`.
- Wird der Kunde geändert, wird ein nicht passender Ansprechpartner geleert.
- E-Mail-Versand (Angebot, Auftragsbestätigung) geht an den Ansprechpartner, sofern dieser eine E-Mail-Adresse hat. Sonst an den Kunden (Fallback).
- Gilt für alle Verkaufsarten (Abo, Vermietung, normaler Verkauf), da alles `sale.order` ist.

## Technik
- `partner_mail_id` (computed) liefert den Empfänger.
- Die Templates `sale.email_template_edi_sale` und `sale.mail_template_sale_confirmation` nutzen `partner_to = {{ object.partner_mail_id.id }}`.

## Installation
1. Ordner `sale_contact_person` ins Addons-Verzeichnis kopieren.
2. Apps → „Apps-Liste aktualisieren“ → **Verkauf: Ansprechpartner** installieren.

## Abhängigkeiten
`sale`

## Hinweise
- Eigene oder abgeleitete Mail-Templates (z. B. Abo/Vermietung) müssen `partner_to` ebenfalls auf `{{ object.partner_mail_id.id }}` setzen.
- Falls die Überschreibung von `_mail_get_partner_fields` in Odoo 19 Probleme macht, kann sie entfernt werden. Das Template allein genügt für den Composer-Versand.
