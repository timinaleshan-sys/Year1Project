class BusinessCollection:
    """ Class BusinessCollection manages customer,product and expense records,Attributes:
    records:list, Methods: add_record,remove_record, display_records, write_to_file """

    def __init__(self):
            self.records = []

    def add_record(self, record):
        self.records.append(record)

    def remove_record(self, record):
        if record in self.records:
            self.records.remove(record)

    def display_records(self):
        for record in self.records:
            print(record)

    def write_to_file(self):
        with open("business_report.txt", "w") as file:
            for record in self.records:
                file.write(str(record) + "\n")

class InvalidAmountException(Exception):
    """ Class InvalidAmountException handles invalid
    financial amounts, Attributes: value, Methods: str """

    def __init__(self, value):
        self.value = value

    def __str__(self):
        return f"Invalid amount: {self.value} Amount must be positive."