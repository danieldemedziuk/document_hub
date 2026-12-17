from odoo import Command
from odoo.tests import tagged
from odoo.tests.common import TransactionCase, new_test_user


@tagged('post_install', '-at_install', 'document_hub')
class TestSaleOfferDraft(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        template = cls.env['sale_offer.template'].create({'name': 'Test template'})
        cls.env['ir.config_parameter'].sudo().set_param('sale_offer.default_template_id', str(template.id))
        cls.env.company.lead_code_start = 1
        cls.partner = cls.env['res.partner'].create({'name': 'Test partner'})
        cls.obtained = cls.env['crm.obtained'].create({'name': 'Test source'})
        cls.offer_manager = new_test_user(
            cls.env, login='dh_offer_manager', groups='base.group_user,sale_offer.group_sale_offer_manager')
        cls.folder = cls.env.ref('document_hub.folder_administration_inbox')

    def _offer_with_document(self, state):
        lead = self.env['crm.lead'].create(
            {'name': 'Control cabinet', 'partner_id': self.partner.id, 'obtained_id': self.obtained.id})
        offer = self.env['sale_offer'].create({'name': 'Offer', 'partner_id': self.partner.id, 'crm_id': lead.id})
        offer.write({'state': state})
        document = self.env['document_hub.document'].create({
            'topic': offer.name,
            'folder_id': self.folder.id,
            'file_ids': [Command.create({'name': 'order.pdf', 'raw': b'order'})],
        })
        return offer, document

    def test_setting_several_offers_to_draft_removes_files_from_each_document(self):
        sent_offer, sent_document = self._offer_with_document('sent')
        cancelled_offer, cancelled_document = self._offer_with_document('cancel')

        (sent_offer | cancelled_offer).with_user(self.offer_manager).action_draft()

        self.assertRecordValues(sent_offer | cancelled_offer, [{'state': 'draft'}, {'state': 'draft'}])
        self.assertFalse(sent_document.file_ids)
        self.assertFalse(cancelled_document.file_ids)

    def test_offer_already_in_draft_keeps_document_files(self):
        offer, document = self._offer_with_document('draft')

        offer.with_user(self.offer_manager).action_draft()

        self.assertEqual(len(document.file_ids), 1)
