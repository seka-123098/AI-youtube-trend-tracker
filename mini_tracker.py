import json
import csv

def export_csv():
    with open("videos.csv", "w",newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f,fieldnames=['title','views','hours'])
        writer.writeheader()
        writer.writerows(videos)
    print("saved to videos.csv")

def save_videos():
    with open("videos.json", "w") as f:
        json.dump(videos, f, indent=4)# dump function(return in dict) dumps(what to dump , where to dump, spacing) 

def load_videos():
    try:
        with open("videos.json") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

    
videos = load_videos()


def Add():
    title = input("title : ")
    while True:
        try:
            views = int(input("views : "))
            if views >= 0:
                break
            else :
                print('enter positive whole numbers')
        except ValueError:
            print("write the proper value")
    while True:
       try:
           hours = float(input("hours : "))
           if hours > 0 :
            videos.append({"title" : title, "views" : views, "hours" : hours})
            save_videos()
            break
           else:
               print("Enter positive value")
       except ValueError:
           print("enter posivitve number")
 
            
def list_videos():
    
    if not videos:
        print("no videos yet")
        
    for video in videos:
        print(f"title {video['title']} | views {video['views']} | hours {video['hours']}")


def search():
    word = input("word to search").lower()
    found = False
    for video in videos:
        if word in video["title"].lower():
            print(f"{video['title']} | {video['views']} | {video['hours']}")
            found = True
    if not found:
        print("no video found")
        
        
def Rank():
    if not videos:
            print("no videos yet")
    def speed(video):
        return video["views"]/video["hours"]

    ranked = sorted(videos, key=speed, reverse=True)

    for video in ranked:
        print(f"{video['title']}: {speed(video):.0f} views per hour")

while True:
    print("\n1.Add  2.list  3.Search  4.Rank   5.Export  6.Quit")
    choice = input("Choose: ")
    
    if choice == "6":
        break
    elif choice == "1":
        Add()
    elif choice == "2":
        list_videos()
    elif choice == "3":
        search()
    elif choice == "4":
        Rank()
    elif choice == "5":
        export_csv()
    else : 
        print("Invalid choice")


