# Copyright 2014 Camptocamp, Akretion, Numérigraphe
# Copyright 2016 Sodexis
# Copyright 2019 Sergio Díaz <sergiodm.1989@gmail.com>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo import api, models, modules
from odoo.tools import config


class ProductProduct(models.Model):
    _inherit = "product.product"

    def _compute_available_quantities_dict(self):
        res, stock_dict = super()._compute_available_quantities_dict()
        apply_immediate_availability = not config["test_enable"] or (
            modules.module.current_test.test_module == "stock_available_immediately"
        )
        if apply_immediate_availability:
            for product in self:
                if product.is_storable:
                    res[product.id]["immediately_usable_qty"] -= stock_dict[product.id][
                        "incoming_qty"
                    ]
        return res, stock_dict

    @api.depends("incoming_qty", "is_storable")
    def _compute_available_quantities(self):
        return super()._compute_available_quantities()
