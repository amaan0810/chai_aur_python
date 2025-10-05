import pymongo
from bson import ObjectId

mongobd_url=''


client = pymongo.MongoClient(mongobd_url)

db = client['ytmanager']
video_collection=db['videos']



def list_videos():
    for video in video_collection.find():
        print(f"{video['_id']} {video['name']} {video['time']}")

def add_video(name,time):
    video_collection.insert_one({"name":name,"time":time})

def update_video(id,name,time):
    video_collection.update_one({'_id':ObjectId(id)},{"$set": {"name":name,"time":time}})
    

def delete_video(id):
    video_collection.delete_one({'_id':id})


def main():
     while True:
        print("\nWelcome to YouTube Manager")
        print("1. List a favorite video")
        print("2. Add a favorite video")
        print("3. Update a favorite video")
        print("4. Delete a favorite video")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        match choice:
            case '1':
                list_videos()
            case '2':
                name=input("Enter Video name : ")
                time=input("Enter Video time : ")
                add_video(name,time)
            case '3':
                id=input("Enter Vdieo ID to Update : ")
                name=input("Enter Video name : ")
                time=input("Enter Video time : ")
                update_video(id, name,time)
            case '4':
                id=input("Enter Vdieo ID to Delete :  ")
                delete_video(id)
            case '5':
                print("Exiting the program. Goodbye!")
                break
            case _:
                print("Invalid choice. Please try again.")

if __name__=="__main__":
    main()