from odoo import fields, models


class MrpProduction(models.Model):
    _inherit = 'mrp.production'

    sale_primary_team_id = fields.Many2one(
        related='sale_primary_id.team_id',
        string="Primary Sale Order's Team",
        store=True,
    )
