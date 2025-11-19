from bill_repository import BillRepositoryInterface
from bill_formatter import BillFormatterInterface

class BillService:
    def __init__(self, repo: BillRepositoryInterface, formatter: BillFormatterInterface):
        self.repo = repo
        self.formatter = formatter

    def submit(self, bill):
        self.repo.save(bill)
        pdf_data = self.formatter.format(bill)
        print("Bill submitted and formatted successfully.")
        return pdf_data
