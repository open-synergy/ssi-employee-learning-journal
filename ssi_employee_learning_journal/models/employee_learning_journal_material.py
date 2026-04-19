# Copyright 2025 OpenSynergy Indonesia
# Copyright 2025 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class EmployeeLearningJournalMaterial(models.Model):
    _name = "employee_learning_journal.material"
    _description = "Employee Learning Journal Material"

    journal_id = fields.Many2one(
        string="# Employee Learning Journal",
        comodel_name="employee_learning_journal",
        required=True,
        ondelete="cascade",
        help="Employee learning journal that owns this material.",
    )
    template_id = fields.Many2one(
        string="Material Template",
        comodel_name="employee_learning_material_template",
        required=False,
        ondelete="restrict",
        help="Material template to auto-fill name and URL.",
    )
    name = fields.Char(
        string="Material Name",
        required=True,
        help="Name of the learning material.",
    )
    url = fields.Char(
        string="URL",
        help="URL of the learning material.",
    )

    @api.onchange("template_id")
    def _onchange_template_id(self):
        if self.template_id:
            self.name = self.template_id.name
            self.url = self.template_id.url    
