# Copyright 2025 OpenSynergy Indonesia
# Copyright 2025 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Employee Learning Journal",
    "version": "14.0.1.0.0",
    "author": "OpenSynergy Indonesia, PT. Simetri Sinergi Indonesia",
    "contributors": [
        "Andhitia Rama <andhitia.r@gmail.com>",
    ],
    "website": "https://simetri-sinergi.id",
    "license": "AGPL-3",
    "depends": [
        "ssi_master_data_mixin",
        "ssi_transaction_open_mixin",
        "ssi_transaction_confirm_mixin",
        "ssi_transaction_done_mixin",
        "ssi_transaction_cancel_mixin",
        "ssi_employee_document_mixin",
        "ssi_m2o_configurator_mixin",
        "ssi_hr",
    ],
    "data": [
        "security/ir_module_category/employee_learning_journal.xml",
        "security/res_groups.xml",
        "security/res_groups/employee_learning_journal.xml",
        "security/ir_model_access/employee_learning_material_template.xml",
        "security/ir_model_access/employee_learning_journal_material.xml",
        "security/ir_model_access/employee_learning_journal.xml",
        "security/ir_rule/employee_learning_journal.xml",
        "ir_sequence/employee_learning_journal.xml",
        "sequence_template/employee_learning_journal.xml",
        "approval_template/employee_learning_journal.xml",
        "policy_template/employee_learning_journal.xml",
        "menu.xml",
        "views/employee_learning_material_template.xml",
        "views/employee_learning_journal.xml",
    ],
    "demo": [
    ],
    "application": False,
}
