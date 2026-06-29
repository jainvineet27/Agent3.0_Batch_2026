from dataclasses import dataclass, field
from datetime import datetime, date

'''
this clss bring for us __init__ method and other relevant methods ... 
we just saved time ..
'''


@dataclass
class Book:
    author: str
    book_name: str
    date: date
    pages_read: int
    tags: list = field(default_factory=list)
    ''' Har robject ki new list bnrgi other har object k sath same tags genre addd hote chla jayengey..'''

    def what_are_disadvantages(self):
        print("dataclass ka main disadvantage validation ka zero support hai — aur Pydantic ye saare pain‑points solve karta hai.")

    def read_book(self, pages: int):
        self.pages_read += pages
        print(
            f'the book {self.book_name} has added new pages {self.pages_read}')


b = Book(author="Vineet", book_name="Chentan bhagat",
         date=datetime.now().strftime('%Y-%m-%D'), tags='v1', pages_read=0)
print(b.__dict__)
b.read_book(100)
b.what_are_disadvantages()


def error_handling(a, b):
    try:
        c = a//b
        print(c)
        ''' agr mei return yha de dunga toh function ka control return ho jayega 
        aur voh else block pe jayega hi nahi...'''
    except ZeroDivisionError:
        return 0
    except ValueError:
        return -1
    except Exception as e:
        return 0
    else:
        print("try block fully ran")
    finally:
        print("close db connection")


print(error_handling(3, 1))
print(error_handling(3, 0))
print(error_handling(3, '0'))
