def register_member():
    member_id=input("Enter Member Id: ")
    member_name=input("Enter Member Name: ")
    contact_num=input("Enter Contact Number: ")
    with open("members.txt","a+") as file:
        file.write(f"Member Id: {member_id}\n")
        file.write(f"Member Name: {member_name}\n")
        file.write(f"Contact Number: {contact_num}\n")
        file.write(f"----------------------\n")
    print("Member Added Successfully")
def check_member(member_id):
    with open("members.txt", "r") as file:
        data = file.readlines()

    for line in data:
        if line.startswith("Member Id:"):
            stored_id = line.split(":")[1].strip()

            if stored_id == member_id:
                print("Member Found")
                return True
    print("Member Id not Found")
    return False
