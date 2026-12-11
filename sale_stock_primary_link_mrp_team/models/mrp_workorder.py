from odoo import fields, models


class MrpWorkorder(models.Model):
    _inherit = 'mrp.workorder'

    sale_primary_team_id = fields.Many2one(
        related='sale_primary_id.team_id',
        string="Primary Sale Order's Team",
        store=True,
    )
