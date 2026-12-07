from odoo.tests.common import TransactionCase


class TestDemo2(TransactionCase):
    def test_partner_code(self):
        partner = self.env["res.partner"].create({"name": "Demo2", "demo2_code": "D2"})
        self.assertEqual(partner.demo2_code, "D2")
