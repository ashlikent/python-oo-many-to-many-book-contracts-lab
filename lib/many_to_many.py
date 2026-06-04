class Author:
    def __init__(self, name):
        self.name = name

    def contracts(self):
        matching_contracts = []

        for contract in Contract.all:
            if contract.author == self:
                matching_contracts.append(contract)

        return matching_contracts

    def books(self):
        book_list = []

        for contract in self.contracts():
            book_list.append(contract.book)

        return book_list

    def sign_contract(self, book, date, royalties):
        return Contract(self, book, date, royalties)

    def total_royalties(self):
        total = 0

        for contract in self.contracts():
            total += contract.royalties

        return total


class Book:
    def __init__(self, title):
        self.title = title

    def contracts(self):
        matching_contracts = []

        for contract in Contract.all:
            if contract.book == self:
                matching_contracts.append(contract)

        return matching_contracts

    def authors(self):
        author_list = []

        for contract in self.contracts():
            author_list.append(contract.author)

        return author_list


class Contract:
    all = []

    def __init__(self, author, book, date, royalties):
        if not isinstance(author, Author):
            raise Exception("author must be an Author")

        if not isinstance(book, Book):
            raise Exception("book must be a Book")

        if not isinstance(date, str):
            raise Exception("date must be a string")

        if not isinstance(royalties, int):
            raise Exception("royalties must be an integer")

        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties

        Contract.all.append(self)

    @classmethod
    def contracts_by_date(cls, date):
        matching_contracts = []

        for contract in cls.all:
            if contract.date == date:
                matching_contracts.append(contract)

        return matching_contracts