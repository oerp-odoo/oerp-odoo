from odoo import models


class PurchaseComponentStickerInfo(models.AbstractModel):
    _inherit = 'purchase.component.sticker.info'

    def _prepare_data_row(self, po_line, sinfo: str | None, qty: float | None):
        res = super()._prepare_data_row(po_line, sinfo, qty)
        res['Grouping'] = po_line.order_id.purchase_grouping_id.name or None
        return res
