"""
מערכת ניהול תורנויות חיילים
"""

# ============================================================================
# main.py
# אחריות: תפריט ראשי, קלט מהמשתמש, ניתוב לפונקציות
# ============================================================================
from soldier_manager import add_soldier, remove_soldier, get_all_soldiers
from duty_manager import add_duty_to_soldier, update_duty_status, get_soldier_duties

def show_menu() -> None:
    """
    מציגה את התפריט הראשי למשתמש.
    
    מקבלת: כלום
    מחזירה: כלום (מדפיסה לקונסול)
    
    למה הפונקציה קיימת:
    הפרדה בין הצגת התפריט לבין הלוגיקה העסקית.
    אם נרצה לשנות את התצוגה, נשנה רק כאן.
    """
    menu = (*** Soldier Duty Management System ***

    1. Add a new soldier
    2. Remove a soldier
    3. View all soldiers
    4. Add a new duty to a soldier
    5. Update an existing duty status
    6. View duties for a specific soldier
    7. Exit

    --------------------------------------
     )
    print(menu)


def get_user_choice() -> str:
    """
    מקבלת בחירה מהמשתמש.
    
    מקבלת: כלום
    מחזירה: מחרוזת המייצגת את בחירת המשתמש
    
    למה הפונקציה קיימת:
    הפרדת קבלת קלט מהמשתמש מהלוגיקה של עיבוד הבחירה.
    מאפשר להחליף את שיטת הקלט בעתיד (למשל, GUI).
    """
    choice = input("enter your choice: ")
    return choice


def handle_add_soldier() -> None:
    """
    מטפלת בתהליך הוספת חייל חדש.
    מקבלת קלט מהמשתמש וקוראת לפונקציות המתאימות.
    
    מקבלת: כלום
    מחזירה: כלום
    
    למה הפונקציה קיימת:
    מפרידה בין הקלט/פלט לבין הלוגיקה העסקית.
    main.py אחראי על אינטראקציה עם המשתמש,
    soldier_manager.py אחראי על הלוגיקה.
    """
    print("pleace enter name end id of a soldier you wont to add")
    name = input("name: ")
    id = input("id: ")
    add_soldier(id, name)
    


def handle_remove_soldier() -> None:
    """
    מטפלת בתהליך הסרת חייל.
    מקבלת קלט מהמשתמש וקוראת לפונקציות המתאימות.
    
    מקבלת: כלום
    מחזירה: כלום
    
    למה הפונקציה קיימת:
    הפרדה בין UI לבין לוגיקה עסקית.
    """
    print("pleace enter id of a soldier you wont to remove: ")
    id = input("id: ")
    remove_soldier(id)
    

def handle_view_soldiers() -> None:
    """
    מטפלת בתהליך הצגת כל החיילים.
    קוראת לפונקציה המתאימה ומציגה את התוצאה.
    
    מקבלת: כלום
    מחזירה: כלום
    
    למה הפונקציה קיימת:
    הפרדה בין קבלת הנתונים לבין הצגתם.
    """
    get_all_soldiers()
    


def handle_add_duty() -> None:
    """
    מטפלת בתהליך הוספת תורנות לחייל.
    מקבלת קלט מהמשתמש וקוראת לפונקציות המתאימות.
    
    מקבלת: כלום
    מחזירה: כלום
    
    למה הפונקציה קיימת:
    הפרדה בין UI לבין לוגיקה עסקית.
    """
    print("pleace enter a soldier id and duty name and a day of duty")
    id = input("enter a id: ")
    duty_name = input("enter a duty: ")
    day = input("enter a day: ")

    add_duty_to_soldier(id, duty_name, day)
    

def handle_update_duty_status() -> None:
    """
    מטפלת בתהליך עדכון סטטוס תורנות.
    מקבלת קלט מהמשתמש וקוראת לפונקציות המתאימות.
    
    מקבלת: כלום
    מחזירה: כלום
    
    למה הפונקציה קיימת:
    הפרדה בין UI לבין לוגיקה עסקית.
    """
    print("pleace enter a soldier id and a duty name and a new status")
    id = input("enter a id: ")
    duty = input("enter a duty name: ")
    status = input("enter a status: ")

    update_duty_status(id, duty, status)
    return


def handle_view_soldier_duties() -> None:
    """
    מטפלת בתהליך הצגת תורנויות של חייל.
    מקבלת קלט מהמשתמש וקוראת לפונקציות המתאימות.
    
    מקבלת: כלום
    מחזירה: כלום
    
    למה הפונקציה קיימת:
    הפרדה בין UI לבין לוגיקה עסקית.
    """
    print("enter a soldier id")
    id = input("enter id: ")
    get_soldier_duties(id)
    return


def main() -> None:
    """
    הפונקציה הראשית של התוכנית.
    מריצה לולאה ראשית שמציגה תפריט, מקבלת בחירה ומפעילה פעולה.
    
    מקבלת: כלום
    מחזירה: כלום
    
    למה הפונקציה קיימת:
    נקודת הכניסה לתוכנית. מנהלת את הזרימה הראשית.
    """
    while True:
        show_menu()
        choice = get_user_choice()

        try:
            if choice == 1:
                handle_add_soldier()
            if choice == 2:
                handle_remove_soldier()
            if choice == 3:
                handle_view_soldiers()
            if choice == 4:
                handle_add_duty()
            if choice == 5:
                handle_update_duty_status()
            if choice == 6:
                handle_view_soldier_duties()
            if choice.lower() == "exit":
                exit()
            elif:
                print("Please enter a valid input.")
                
            except ValueError as e:
                print(f"\n[!] error: {e}\n")
            
            except KeyError as e:
                print(f"\n[!] error: {e}\n")
        
