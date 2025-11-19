from abc import ABC, abstractmethod

class BillRepositoryInterface(ABC):

    @abstractmethod
    def save(self, bill):
        pass


class MySQLBillRepository(BillRepositoryInterface):

    def save(self, bill):
        print(f"Saving bill {bill.id} to MySQL...")

        return True
