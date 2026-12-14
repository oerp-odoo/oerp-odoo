from odoo.fields import Command
from odoo.tests.common import TransactionCase


class TestExportPurchaseStickerInfoGrouping(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.ResPartner = cls.env['res.partner']
        cls.ProductProduct = cls.env['product.product']
        cls.PurchaseOrder = cls.env['purchase.order']
        cls.PurchaseGrouping = cls.env['purchase.grouping']
        cls.PurchaseComponentStickerInfo = cls.env['purchase.component.sticker.info']
        cls.Wizard = cls.env['purchase.component.sticker.info.export']
        cls.partner_vendor_1 = cls.ResPartner.create(
            {'name': 'MY-VENDOR-1', 'is_company': True}
        )
        cls.product_1 = cls.ProductProduct.create(
            {
                'name': 'P1',
                "default_code": "C1",
            },
        )
        cls.purchase_1 = cls.PurchaseOrder.create(
            {
                'partner_id': cls.partner_vendor_1.id,
                'partner_ref': 'MY-PARTNER-REF-1',
                'order_line': [
                    Command.create(
                        {
                            'product_id': cls.product_1.id,
                            'product_qty': 3,
                            'component_sticker_info': 'A-1 S001 [QTY:3.0]',
                        },
                    )
                ],
            },
        )
        cls.purchase_grouping_1 = cls.PurchaseGrouping.create(
            {'name': 'MY-PURCHASE-GROUPING-1', 'code': 'my-grouping-1'}
        )

    def test_01_prepare_component_sticker_info_with_grouping(self):
        # GIVEN
        self.purchase_1.purchase_grouping_id = self.purchase_grouping_1.id
        # WHEN
        res = self.PurchaseComponentStickerInfo.prepare_data(self.purchase_1)
        # THEN
        self.assertEqual(
            res,
            [
                {
                    'Internal Reference': 'C1',
                    'Vendor Reference': 'MY-PARTNER-REF-1',
                    'Name': 'P1',
                    'Quantity': 3.0,
                    'Info': 'A-1 S001',
                    'Grouping': 'MY-PURCHASE-GROUPING-1',
                },
            ],
        )

    def test_02_prepare_component_sticker_info_without_grouping(self):
        # WHEN
        res = self.PurchaseComponentStickerInfo.prepare_data(self.purchase_1)
        # THEN
        self.assertEqual(
            res,
            [
                {
                    'Internal Reference': 'C1',
                    'Vendor Reference': 'MY-PARTNER-REF-1',
                    'Name': 'P1',
                    'Quantity': 3.0,
                    'Info': 'A-1 S001',
                    'Grouping': None,
                },
            ],
        )
