from odoo import models, fields, api

class Product(models.Model):
    _name = 'stock.product'
    _description = 'Produit en stock'

    name = fields.Char(string='Nom Produit', required=True)
    price = fields.Float(string='Prix')
    quantity = fields.Integer(string='Quantité', default=0)

class StockMove(models.Model):
    _name = 'stock.move'
    _description = 'Mouvement de stock'

    product_id = fields.Many2one('stock.product', string='Produit', required=True)
    quantity = fields.Integer(string='Quantité', required=True)
    move_type = fields.Selection([('in','Entrée'), ('out','Sortie')], string='Type', required=True)
    date = fields.Datetime(string='Date', default=fields.Datetime.now)

    @api.model
    def create(self, vals):
        move = super(StockMove, self).create(vals)
        product = move.product_id
        if move.move_type == 'in':
            product.quantity += move.quantity
        else:
            product.quantity -= move.quantity
        return move
