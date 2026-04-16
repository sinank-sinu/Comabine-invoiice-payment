# -*- coding: utf-8 -*-


{
    'name': 'Combined Invoice Payment',
    'version': '1.0',
    'depends': ['base','account'],
    'application': True,
    'installable': True,
    'sequence': 1,

    'data':[
        'security/ir.model.access.csv',
        'views/account_payment_view.xml',
    ]
}