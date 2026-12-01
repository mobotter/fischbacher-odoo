from odoo import api, fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    partner_contact_id = fields.Many2one(
        "res.partner",
        string="Ansprechpartner",
        compute="_compute_partner_contact_id",
        store=True,
        readonly=False,
        domain="[('parent_id', '=', partner_id), ('type', '=', 'contact')]",
        check_company=False,
        index=True,
    )
    partner_mail_id = fields.Many2one(
        "res.partner",
        string="E-Mail-Empfänger",
        compute="_compute_partner_mail_id",
    )

    @api.depends("partner_id")
    def _compute_partner_contact_id(self):
        for order in self:
            contact = order.partner_contact_id
            if not contact or contact.parent_id != order.partner_id or contact.type != "contact":
                order.partner_contact_id = False

    @api.depends("partner_id", "partner_contact_id", "partner_contact_id.email")
    def _compute_partner_mail_id(self):
        for order in self:
            contact = order.partner_contact_id
            order.partner_mail_id = contact if contact and contact.email else order.partner_id

    def _mail_get_partner_fields(self, introspect_fields=False):
        res = super()._mail_get_partner_fields(introspect_fields=introspect_fields)
        if isinstance(res, dict):
            return res
        return ["partner_mail_id"] + [f for f in res if f != "partner_mail_id"]
