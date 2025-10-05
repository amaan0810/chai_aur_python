import json

my_file="youtube.txt"

def list_videos(videos):
    enumerated_videos = list(enumerate(videos, start=1))
    print("\n")
    print("*"*75)
    for index, video in enumerated_videos:
        print(f"{index} . Name: {video['name']}, Time: {video['time']}")
    

def add_video(videos):
    name=input("Enter the name of the video to add: ")
    time=input("Enter the time of the video to add: ")
    videos.append({'name':name,'time':time})
    save_data_helper(videos)
    print(f"Video '{name}' added successfully.")


def update_video(videos):
    list_videos(videos)
    index = int(input("Enter the index of the video to update: ")) 
    if index < 1 or index > len(videos):
        print("Invalid index. Please try again.")
        return
    name = input("Enter the new name of the video: ")
    time = input("Enter the new time of the video: ")
    videos[index-1] = {'name': name, 'time': time}
    save_data_helper(videos)
    print(f"Video at index {index} updated successfully.")

def delete_video(videos):
    list_videos(videos)
    index = int(input("Enter the index of the video to delete: ")) 
    if index < 1 or index > len(videos):
        print("Invalid index. Please try again.")
        return
    del videos[index-1]
    save_data_helper(videos)
    print(f"Video deleted successfully.")

    


def load_data():
    try:
        with open(my_file, 'r') as file:
           return json.load(file)
    except FileNotFoundError:
        return []


def save_data_helper(videos):
    try:
        with open(my_file, 'w') as file:
            json.dump(videos, file)
    except Exception as e:
        print("An error occurred while saving data:", e)


def main():
    videos=load_data()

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
                list_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
                # print("Deleting a favorite video...")
            case '5':
                print("Exiting the program. Goodbye!")
                break
            case _:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()