# -*- coding: utf-8 -*-

from odoo import models, fields

class AccountPaymentAllocationLine(models.Model):
    _name = 'account.payment.allocation.line'
    _description = 'Payment Allocation Line'

    payment_id = fields.Many2one('account.payment', ondelete='cascade')
    invoice_id = fields.Many2one('account.move', string='Invoice',
                                 domain=[('move_type', '=', 'out_invoice'), ('state', '=', 'posted'),
                                         ('payment_state', '!=', 'paid')])

    amount_total = fields.Monetary(related='invoice_id.amount_total', string='Total Amount', readonly=True)
    amount_residual = fields.Monetary(related='invoice_id.amount_residual', string='Amount Due', readonly=True)
    allocation_amount = fields.Monetary(string='Payment Amount')
    currency_id = fields.Many2one('res.currency', related='payment_id.currency_id')
