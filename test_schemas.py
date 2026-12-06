
import unittest
from schemas import ResumeData, InvoiceData


class TestDocumentSchemas(unittest.TestCase):

    def test_valid_resume(self):
        resume = ResumeData(
            name="Rahul Sharma",
            email="rahul.sharma@gmail.com",
            phone="9876543210",
            skills=["Python", "SQL"],
            education=["BE Computer Engineering"],
            experience=["Data Analyst Intern"]
        )

        self.assertEqual(resume.name, "Rahul Sharma")
        self.assertIn("Python", resume.skills)

    def test_resume_optional_fields(self):
        resume = ResumeData(name="Rahul Sharma")

        self.assertIsNone(resume.email)
        self.assertEqual(resume.skills, [])

    def test_valid_invoice(self):
        invoice = InvoiceData(
            invoice_number="INV-2026-001",
            currency="INR",
            subtotal=10000,
            tax=1800,
            total=11800
        )

        self.assertEqual(invoice.total, 11800)
        self.assertEqual(invoice.currency, "INR")

    def test_invoice_optional_fields(self):
        invoice = InvoiceData(invoice_number="INV-001")

        self.assertIsNone(invoice.total)
        self.assertEqual(invoice.line_items, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
