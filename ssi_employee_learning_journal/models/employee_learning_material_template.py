# Copyright 2025 OpenSynergy Indonesia
# Copyright 2025 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class EmployeeLearningMaterialTemplate(models.Model):
    _name = "employee_learning_material_template"
    _description = "Employee Learning Material Template"
    _inherit = [
        "mixin.master_data",
        ]

    url = fields.Char(
        string="URL",
        help="URL of the learning material template.",
    )    
