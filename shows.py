SHOWS = [
    "Avatar",
    "Ben 10",
    "Arthur",
    "Spongbob"
]

def main ():   
    cleaned_shows = [] 
    for show in SHOWS:
        cleaned_shows.append(show.title().title())
    
    print(", ".join(cleaned_shows))


main()
