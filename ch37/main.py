from tables import create_tables
from services import create_user
from services import create_post
from services import get_all_users
from services import get_user_by_id
from services import get_post_by_users
from services import update_user_email
from services import delete_post

## Create Table
create_tables()


## Create User
# create_user("sonam", "sonam@forexample")
# create_user("nam", "nam@forexample")
# create_user("so", "so@forexample")
# create_user("sm", "sm@forexample")


## Create post
# create_post(1, "sonam bewafa", "sonam bewafa hai")
# create_post(2, "bewafa", "sonam bewafa nhi")
# create_post(3, "sonam", "sonam bewafa ho skti")
# create_post(4, "sm", "sonam bewafa ho skti")




# id = input("enter your id : ")
# title = input("enter your title : ")
# content = input("enter your content : ")

# create_post(int(id), title, content)



# ## Read data
# print(get_user_by_id(1))


## All Users
# print(get_all_users())
## create a for loop for that
# for user in get_all_users():
#     print(user)

# print(get_post_by_users(1))




## update email
update_user_email(1, "sonam@newexample")


## delete post
delete_post(1)