from abc import ABC, abstractmethod

class BillFormatterInterface(ABC):

    @abstractmethod
    def format(self, bill):
        pass


class PDFFormatter(BillFormatterInterface):

    def format(self, bill):
        print(f"Formatting bill {bill.id} into PDF...")
        return f"PDF_DATA_FOR_{bill.id}"
