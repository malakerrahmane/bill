from bill import Bill
from bill_repository import MySQLBillRepository
from bill_formatter import PDFFormatter
from bill_service import BillService

if __name__ == "__main__":
    bill = Bill(items=["item1", "item2"])

    repo = MySQLBillRepository()
    formatter = PDFFormatter()

    service = BillService(repo, formatter)

    pdf_result = service.submit(bill)
    print(pdf_result)
