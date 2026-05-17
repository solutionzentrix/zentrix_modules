{
    'name': 'Invoice Customer Reference',
    'version': '17.0.1.0.0',
    'category': 'Accounting',
    'summary': 'Append customer reference to invoices',
    'description': """
Invoice Customer Reference

This module appends customer references to customer invoices.
""",
    'author': 'Zentrix',
    'website': 'https://zentrixsolutions.odoo.com',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'account',
    ],
    'data': [
        'views/inherit_account_move_view.xml',
    ],
    'images': ['static/description/banner.gif', ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
