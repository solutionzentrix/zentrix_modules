{
    'name': 'Invoice Customer Reference',
    'version': '17.0.1.0.0',
    'author': 'Creative Solutions',
    'depends': ['base','account'],
    'category': 'Accounting',
    'summary': 'Append customer reference to invoice',
    'license': 'LGPL-3',
    'data': [
        'views/inherit_account_move_view.xml',
    ],
    'installable': True,
    'application': False,
    'price': 0,
    'currency': 'USD',
}