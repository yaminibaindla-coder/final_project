class user:
    def __init__(self, username, role):
        self.username = username
        self.role = role
        self.favorit = []


class Recipe_Creator:
    def __init__(self, id, name, description, seller):
        self.id = id
        self.name = name
        self.description = description
        self.seller = seller
        self.rating = []
        self.comment = []   

 # list of users
users = []    
 # list of recipes  
recipes = []     


# ************ REGISTER ****************
def register():
    username = input("Enter your Name : ")
    role = input("Enter the role (seller/buyer) : ")
    users.append(user(username, role))
    print("Register successful!")


# ************ LOGIN ****************
def login():
    username = input("Enter username: ")

    for u in users:
        if u.username == username:
            return u

    print("Username not found!")
    return None


# ************ ADD RECIPES ***************
def add_recipe(current_user):
    if current_user.role != "seller":
        print("Only seller can add recipes!")
        return

    id = int(input("Enter your id : "))
    name = input("Enter recipe name : ")
    description = input("Enter recipe description : ")

    recipes.append(Recipe_Creator(id, name, description, current_user.username))
    print("Recipe added!")


# ************* VIEW RECIPES *****************
def view_recipes():
    if not recipes:
        print("No recipes available!")
        return

    for r in recipes:
        print("\n------------------")
        print("ID:", r.id)
        print("Name:", r.name)
        print("Description:", r.description)
        print("Seller:", r.seller)
        print("Ratings:", r.rating)
        print("Comments:", r.comment)  


# ************* RATE & COMMENT ***************
def rate_recipe():
    id = int(input("Enter recipe ID: "))

    for r in recipes:
        if r.id == id:
            rating = int(input("Give rating (1-5): "))
            comment = input("Enter comment: ")

            r.rating.append(rating)
            r.comment.append(comment)

            print("Feedback added!")
            return

    print("Recipe not found!")


# ************* ADD TO FAVORITE ***************
def add_favorite(current_user):
    id = int(input("Enter recipe ID: "))

    for r in recipes:
        if r.id == id:
            if r not in current_user.favorit:
                current_user.favorit.append(r)
                print("Added to favorite!")
            else:
                print("Already in favorite!")
            return

    print("Recipe not found!")


# ************* VIEW FAVORITE ***************
def view_favorites(current_user):
    if not current_user.favorit:
        print("No favorite recipes!")
        return

    for r in current_user.favorit:
        print("\n⭐ Favorite")
        print("ID:", r.id)
        print("Name:", r.name)
        print("Seller:", r.seller)


# ************* MAIN PROGRAM ***************
while True:
    print("\n___Welcome To Foodie System___")
    print("1.Register")
    print("2.Login")
    print("3.Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        register()

    elif choice == "2":
        current_user = login()   

        if current_user:
            while True:
                print("\n----- MENU -----")
                print("1. Add Recipe")
                print("2. View Recipes")
                print("3. Rate & Comment")
                print("4. Add to Favorite")
                print("5. View Favorites")
                print("6. Logout")

                ch = input("Enter choice: ")

                if ch == "1":
                    add_recipe(current_user)
                elif ch == "2":
                    view_recipes()
                elif ch == "3":
                    rate_recipe()
                elif ch == "4":
                    add_favorite(current_user)
                elif ch == "5":
                    view_favorites(current_user)
                elif ch == "6":
                    print("Logged out!")
                    break
                else:
                    print("Invalid choice!")

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")