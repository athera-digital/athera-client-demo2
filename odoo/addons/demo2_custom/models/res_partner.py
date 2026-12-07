from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    demo2_code = fields.Char("Demo2 code")
