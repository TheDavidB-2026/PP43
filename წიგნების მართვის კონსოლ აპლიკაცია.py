from datetime import datetime
from typing import List, Optional

class Book:

    def __init__(self, title: str, author: str, year: int) -> None:
        self.title = title
        self.author = author
        self.year = year

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value:str) -> None:
        cleaned=value.strip()
        if not cleaned:
            raise ValueError("წიგნის სათაური ცარიელი ვერ იქნება")
        self._title = cleaned

    @property
    def author(self) -> str:
        return self._author

    @author.setter
    def author(self, value:str) -> None:
        cleaned=value.strip()
        if not cleaned:
            raise ValueError("ავტორის სახელი ვერ იქნება ცარიელი")
        self._author = cleaned

    @property
    def year(self) -> int:
        return self._year

    @year.setter
    def year(self, value:int) -> None:
        current_year = datetime.now().year
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("წელი აუცილებლად უნდა იყოს მთელი რიცხვი")
        if value<1 or value>current_year:
            raise ValueError(f"გამოცემის წელი უნდა იყოს 1 წლიდან {current_year} წლის ჩათვლით შუალედში")
        self._year = value

    def get_details(self) -> str:
        return (f"[ბეჭდური წიგნი] სათაური: \"{self.title}\"|"
            f"ავტორი: {self.author} |წელი: {self.year}")

    def __str__(self) -> str:
        return self.get_details()

class EBook(Book):
    def __init__(self, title: str, author: str, year: int, file_format: str="PDF") -> None:
        super().__init__(title, author, year)
        self.file_format = file_format

    @property
    def file_format(self) -> str:
        return self._file_format

    @file_format.setter
    def file_format(self, value:str) -> None:
        cleaned=value.strip().upper()
        if not cleaned:
            raise ValueError("ფაილის ფორმატი ვერ იქნება ცარიელი")
        self._file_format = cleaned

    def get_details(self) -> str:
        return (f"[ელ. წიგნი({self.file_format})] სათაური: \"{self.title}\"| "
            f"ავტორი: {self.author} |წელი: {self.year}")

class BookManager:

    def __init__(self) -> None:
        self._books: List[Book] = []

    def add_book(self, book: Book) -> None:
        if not isinstance(book, Book):
            raise TypeError("დასამატებელი ობიექტი უნდა იყოს Book ან მისი ქვეკლასის მაგალითი")
        self._books.append(book)

    def get_all_books(self) -> List[Book]:
        return list(self._books)

    def search_by_title(self, query: str) -> List[Book]:
        cleaned_query = query.strip().lower()
        if not cleaned_query:
            raise ValueError("მოსაძებნი სათაური ვერ იქნება ცარიელი")
        return [book for book in self._books if cleaned_query in book.title.lower()]

class ConsoleUI:

    def __init__(self, manager: BookManager) -> None:
        self.manager = manager

    @staticmethod
    def _prompt_non_empty(prompt_text: str) -> str:
        while True:
            value = input(prompt_text).strip()
            if value:
                return value
            print("ეს ადგილი ცარიელი ვერ იქნება. ახლიდან სცადეთ")

    @staticmethod
    def _prompt_year(prompt_text: str) -> int:
        current_year = datetime.now().year
        while True:
            raw=input(prompt_text).strip()
            try:
                year=int(raw)
                if year>current_year or year<1:
                    print(f"შეცდომა: წელი უნდა იყოს 1-იდან {current_year} წლის ჩათვლით შუალედში")
                    continue
                return year
            except ValueError:
                print("შეიყვანეთ მთელი რიცხვი")

    def handle_add_book(self) -> None:
        print("\n ახალი წიგნის დამატება")
        book_type=input("ტიპი 1: ბეჭდური წიგნი, ტიპი 2: ელექტრონული წიგნი ")
        #default არის 1
        title=self._prompt_non_empty("შეიყვანეთ სათაური: ")
        author=self._prompt_non_empty("შეიყვანეთ ავტორი: ")
        year=self._prompt_year("შეიყვანეთ წელი: ")

        try:
            if book_type=="2":
                fmt=self._prompt_non_empty("შეიყვანეთ ფორმატი (მაგალითად, pdf ან epub)")
                book: Book =EBook(title=title,author=author,year=year,file_format=fmt)
            else:
                book=Book(title=title,author=author,year=year)

            self.manager.add_book(book)
            print("წიგნი დამატებულია")

        except ValueError as exc:
            print(f"დადასტურების შეცდომა: {exc}")

    def handle_view_books(self) -> None:
        print("\n ყველა წიგნის სია")
        books=self.manager.get_all_books()
        if not books:
            print("სია ცარიელია. დაამატეთ წიგნი")
            return

        for idx, book in enumerate(books, start=1):
            print(f"{idx}. {book.get_details()}")

    def handle_search_book(self) -> None:
        print("\nწიგნის ძებნა სათაურით")
        try:
            query=self._prompt_non_empty("შეიყვანეთ სათაური: ")
            matches: optional[List[Book]] = self.manager.search_by_title(query)
            if not matches:
                print(f"წიგნი სათაურით \"{query}\" ვერ მოიძებნა")
                return

            print(f"ნაპოვნია {len(matches)} შედეგი: ")
            for idx, book in enumerate(matches, start=1):
                print(f"{idx}. {book.get_details()}")

        except ValueError as exc:
            print(f"შეცდომა: {exc}")

    def run(self) -> None:
        while True:
            print("\nწიგნების მართვის სისტემა")
            print("1. წიგნის დამატება")
            print("2. ყველა წიგნის ნახვა")
            print("3. წიგნის ძებნა სათაურით")
            print("4. გასვლა")

            choice=input("აირჩიეთ მოქმედება 1, 2, 3 ან 4").strip()
            if choice=="1":
                self.handle_add_book()
            elif choice=="2":
                self.handle_view_books()
            elif choice=="3":
                self.handle_search_book()
            elif choice=="4":
                print("გასაგებია. ნახვამდის")
                break
            else:
                print("შეიყვანეთ 1, 2, 3 ან 4")

if __name__ == "__main__":
    app_ui = ConsoleUI(BookManager())
    app_ui.run()