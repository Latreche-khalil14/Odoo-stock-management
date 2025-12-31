{
    'name': 'Stock Management',
    'version': '1.0',
    'summary': 'Module pour gérer le stock des produits',
    'description': 'Module ERP pour suivre les produits et mouvements de stock',
    'category': 'Inventory',
    'author': 'Latreche Khalil',
    'depends': ['base'],
    'data': [
        'views/stock_views.xml',
        'views/stock_dashboard.xml',
    ],
    'installable': True,
    'application': True,
}
