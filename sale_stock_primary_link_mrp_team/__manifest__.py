# Author: Andrius Laukavičius. Copyright: Andrius Laukavičius.
# See LICENSE and COPYRIGHT files for details.
{
    "name": "Primary Sale Order's Team on Manufacturing",
    "version": "17.0.1.0.0",
    "summary": "Show primary Sale Order Team on MRP orders and work orders",
    "license": "LGPL-3",
    "author": "Andrius Laukavičius",
    "website": "https://timefordev.com",
    "category": "Inventory/Manufacturing",
    "depends": [
        # oerp-odoo
        "sale_stock_primary_link_mrp",
    ],
    "data": [
        "views/mrp_production.xml",
        "views/mrp_workorder.xml",
    ],
    "installable": True,
}
