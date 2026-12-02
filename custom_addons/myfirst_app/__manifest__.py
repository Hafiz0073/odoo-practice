{
    'name': 'My First App',
    'version': '1.0.1.0.0',
    'category': 'Hobby',
    'summary': 'My First App in odoo 19.0 as a demo purpose',
    'description': """
    Training module in odoo 19.
    models==>>views==>actions
    with seperate XML
    """,
    'author': 'Hafizur Rahman',
    'website': 'https://yearstech.com/',
    'depends': ['base'],
    'data':[
        'security/ir.model.access.csv', # ALWAYS FIRST
        'views/myfirst_model_views.xml',
    ],
    'icon':'mmyfirst_app/static/description/icon.png'
    'installable':True,
    'application':True,
    'license':'LGPL-3'
}