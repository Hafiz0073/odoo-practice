from odoo import models,fields

class MyFirstModel(models.Model):
    _name='myfirst.model',
    _description = 'My First Model',

    name=fields.Char(string='Name', required=True),
    long_text=fields.Char(string='Long Text'),
    an_int=fields.Integer(string='An int Value'),
    a_boolean=fields.Boolean(string='And Boolean Value'),
    a_date=fields.Date(string='Date Value'),
    a_datetime=fields.Date(string='Date Value'),
    a_selection=fields.Selection(
        selection=[
            ('option1','option1'),
            ('option2','option2'),
        ],
        string='Please select the option',
    ),
    a_html=fields.Html(string='HTML Value'),
    a_binary=fields.Binary(string='Binary Value'),
    an_integer=fields.Integer(string='An int Value'),
