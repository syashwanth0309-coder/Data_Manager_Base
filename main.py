from manager import ProductManager
from models import FoodProduct, MedicineProduct


man = ProductManager()
conti = True


while conti:
    print("\n--- Product Management System ---")
    print("1. Add Product")
    print("2. View Food")
    print("3. View Medicine")
    print("4. View All Products")
    print("5. Search Product")
    print("6. Update Product")
    print("7. Delete Product")
    print("8. EXIT")

    choice = input("Enter the choice: ").strip()

    if not choice:
        continue

    if choice == "1":
        man.add_product()
    elif choice == "2":
        man.view_by_types(FoodProduct)
    elif choice == "3":
        man.view_by_types(MedicineProduct)
    elif choice == "4":
        man.view_products()
    elif choice == "5":
        man.search_product()
    elif choice == "6":
        man.update_product()
    elif choice == "7":
        man.delete_product()
    elif choice == "8":
        break

    con = input("\nDo you want to continue? (y/n): ").strip().lower()
    if con != "y":
        conti = False
