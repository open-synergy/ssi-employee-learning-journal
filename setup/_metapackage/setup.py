import setuptools

with open('VERSION.txt', 'r') as f:
    version = f.read().strip()

setuptools.setup(
    name="odoo14-addons-open-synergy-ssi-employee-learning-journal",
    description="Meta package for open-synergy-ssi-employee-learning-journal Odoo addons",
    version=version,
    install_requires=[
        'odoo14-addon-ssi_employee_learning_journal',
    ],
    classifiers=[
        'Programming Language :: Python',
        'Framework :: Odoo',
        'Framework :: Odoo :: 14.0',
    ]
)
