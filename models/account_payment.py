# -*- coding: utf-8 -*-

from odoo import models, fields

class AccountPayment(models.Model):
    _inherit = 'account.payment'

    allocation_line_ids = fields.One2many(
        'account.payment.allocation.line',
        'payment_id',
        string='Invoice Allocations')

    def action_post(self):
        """This function is to,while clicking the confirm button open the existing
         wizard and set the default amount """
        res = super(AccountPayment, self).action_post()

        if self.allocation_line_ids:
            invoice_ids = self.allocation_line_ids.mapped('invoice_id').ids

            if invoice_ids:
                return {
                    'name': 'Register Payment',
                    'type': 'ir.actions.act_window',
                    'res_model': 'account.payment.register',
                    'view_mode': 'form',
                    'view_id': self.env.ref('account.view_account_payment_register_form').id,
                    'target': 'new',
                    'context': {
                        'active_model': 'account.move',
                        'active_ids': invoice_ids,
                        'default_amount': self.allocation_line_ids.allocation_amount,
                    },
                }
        return res






