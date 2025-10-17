book_1_title =input("enter first book's title: ")
book_1_price =float(input("enter first book's price: "))
book_1_quantity =int(input("enter quantity of the first book:"))

book_2_title =input("enter second book's title: ")
book_2_price =float(input("enter second book's price: "))
book_2_quantity =int(input("enter quantity of the second book: "))

book_3_title =input("enter third book's title: ")
book_3_price =float(input("enter third book's price: "))
book_3_quantity =int(input("enter quantity of the third book: "))

name=input("enter name: ")
is_faculty_staff =input("are you a faculty staff?(yes/no): ").lower() =="yes"
is_textbook_order =input("is this a textbook order?(yes/no): ").lower() =="yes"
bulk_discount =input("is this a bulk discount order?(yes/no): ").lower() =="yes"
number_of_books = book_1_quantity + book_2_quantity + book_3_quantity 
subtotal = (book_1_price * book_1_quantity) + (book_2_price * book_2_quantity) + (book_3_price * book_3_quantity)


faculty_discount_eligibility = is_faculty_staff 
textbook_discount_eligibility = is_textbook_order
bulk_discount_eligibility = bulk_discount 
faculty_discount_amount = faculty_discount_eligibility * subtotal * 0.2    
textbook_discount_amount = textbook_discount_eligibility * subtotal * 0.25 
bulk_discount_amount = bulk_discount_eligibility * subtotal * 0.08

is_faculty_staff = 0.20 * subtotal
is_textbook_order = 0.25 * subtotal 
bulk_discount = 0.08 * subtotal 
main_discount = is_faculty_staff * (is_textbook_order)
small_order_fee = (number_of_books < 3) * 10000
total_discount =(main_discount+bulk_discount)
subtotal_after_discount = subtotal-total_discount
tax = (is_textbook_order == False) * 0.05 * subtotal_after_discount
Shipping: 20000
print(f' \nDISCUNT AND FEES')
print(f'\n{'='*40}')
print(f'faculty_dicount_amount: {faculty_discount_amount}')
print(f'textbook_discount_amount: {textbook_discount_amount}')
print(f'bulk_discount_amount: {bulk_discount_amount}')
print(f'\nSubtotal before discount: {subtotal}')
print(f'Subtotal after discount: {subtotal_after_discount}')
print(f'Tax: {tax}')
print(f'Small order fee: {small_order_fee}')
print(f'Shipping; 20000')
print(f'\nTotal amount due: {(subtotal_after_discount + tax + small_order_fee + 20000)}')
print(f'\n{'='*40}')