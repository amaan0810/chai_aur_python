import sqlite3

conn=sqlite3.connect('youtube_videos.db')
cursor=conn.cursor()

cursor.execute(''' 
    CREATE TABLE IF NOT EXISTS videos(
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            time TEXT NOT NULL 
        )
''')


def list_videos():
    cursor.execute('''
        SELECT * from videos
    ''')
    for row in cursor.fetchall():
        print(f" {row[0]}  {row[1]}  {row[2]} ")

def add_video(name,time):
    cursor.execute('''
        INSERT INTO videos (name,time) VALUES (?,?)
    ''', (name,time))
    conn.commit()


def update_video(id, name, time):
    cursor.execute('UPDATE videos set name=?, time=? where id=?',(name,time,id))
    conn.commit()

def delete_video(id):
    cursor.execute("DELETE from videos where id=?",(id,))
    conn.commit()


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

    conn.close()



if __name__=="__main__":
    main()