from odoo import models, api, _

class GlobalRecordFinder(models.AbstractModel):
    _name = 'global.record.finder'
    _description = 'Global Record Finder'

    @api.model
    def search_records(self, search_value):
        if not search_value or len(search_value) < 3:
            return []

        results = []
        # List of models and their reference fields to search
        models_to_search = [
            ('sale.order', 'name', _('Sale Order')),
            ('purchase.order', 'name', _('Purchase Order')),
            ('stock.picking', 'name', _('Transfer')),
            ('account.move', 'name', _('Invoice/Bill')),
            ('stock.lot', 'name', _('Lot/Serial Number')),
            ('crm.lead', 'name', _('Lead/Opportunity')),
        ]

        for model_name, field_name, label in models_to_search:
            try:
                model = self.env[model_name]
                # We search for exact match or starting with
                records = model.search([(field_name, 'ilike', search_value)], limit=5)
                for record in records:
                    results.append({
                        'id': record.id,
                        'name': record.display_name,
                        'model': model_name,
                        'category_label': label,
                    })
            except Exception:
                # Fallback if module is not installed or model doesn't exist
                continue

        return results
