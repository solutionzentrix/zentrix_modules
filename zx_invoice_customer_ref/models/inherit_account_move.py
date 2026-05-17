from odoo import models, fields, api

class AccountMove(models.Model):
    _inherit = 'account.move'

    custom_invoice_name = fields.Char(
        string='Custom Invoice Name',
        compute='_compute_custom_invoice_name',
        store=True
    )

    @api.depends('name', 'partner_id')
    def _compute_custom_invoice_name(self):
        for move in self:
            if move.name and move.partner_id:
                move.custom_invoice_name = (
                    f"{move.name} - {move.partner_id.name}"
                )
            else:
                move.custom_invoice_name = move.name