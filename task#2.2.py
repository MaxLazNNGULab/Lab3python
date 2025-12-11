class Book:
    def __init__(self, name, author, pages):
        self.name = name
        self.author = author
        self.pages = pages

    def print(self):
        print(f"Книга: '{self.name}', Автор: {self.author}, Страниц: {self.pages}")

    def SetName(self, new_name):
        self.name = new_name

    def Price(self, cost_per_page):
        return self.pages * cost_per_page

class PublishingHouse(Book):
    def __init__(self, name, author, pages, copies, language):
        super().__init__(name, author, pages)
        self.copies = copies
        self.language = language

    def print(self):
        print(f"Издательство:\n"
              f"Название: {self.name}\nАвтор: {self.author}\n"
              f"Страниц: {self.pages}\nТираж: {self.copies}\nЯзык: {self.language}")

    def SetPr(self, new_copies):
        self.copies = new_copies

    def SetLanguage(self, lang):
        self.language = lang

    def PriceAll(self, cost_per_page):
        price_one = self.Price(cost_per_page)
        return price_one * self.copies


book = Book("Война и Мир", "Толстой", 1200)
book.print()
print("Цена книги:", book.Price(3))

pub = PublishingHouse("Гарри Поттер", "Роулинг", 500, 2000, "английский")
pub.print()
print("Цена всего тиража:", pub.PriceAll(2))
