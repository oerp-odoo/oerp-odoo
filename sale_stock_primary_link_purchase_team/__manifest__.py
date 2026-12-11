# Author: Andrius Laukavičius. Copyright: Andrius Laukavičius.
# See LICENSE and COPYRIGHT files for details.
{
    "name": "Primary Sale Order's Team on Purchase",
    "version": "17.0.1.0.0",
    "summary": "Show primary Sale Order Team on purchase orders",
    "license": "LGPL-3",
    "author": "Andrius Laukavičius",
    "website": "https://timefordev.com",
    "category": "Inventory/Purchase",
    "depends": [
        # oerp-odoo
        "sale_stock_primary_link_purchase",
    ],
    "data": ["views/purchase_order.xml"],
    "installable": True,
}
