# Task2
This is how my program works. 

First, it creates the variable total_seconds and sets it as 0 so we can add the numbers to it, and it creates the dictionary artists.

So, with "with open("C:/Users/antmi/Downloads/plays.txt", "r") as file:":
my program opens the specific file and saves it as a variable with the name 'file'.
Then, with:    " for line in file:
                 parts = line.split("|")
It makes it so that every line in that file is split into parts when the character  "|" appears.

Then, with:
 artist = parts[1].strip()
        seconds = int(parts[-1].strip())
It saves as the variable artists the 2nd part of the line( since it reads from 0,1,2...)
and then it saves as a variable the last part of the line (since it reads -1,-2...) and removes any spaces as well as turn it into an integer.

Then, with: total_seconds += seconds
as it reads the seconds of each line it adds them up to the total sum.

Then, with:  if artist in artists:
            artists[artist] += seconds
        else:
            artists[artist] = seconds
as it reads the artist of each line if it finds an artist that has already been registered  it adds the seconds to their original seconds. If the artist it finds isnt registered, it saves the seconds as that artists original seconds.

Then, with: total_minutes = total_seconds // 60
it rounds up the total seconds into minutes using the float division to make sure it rounds them up to the nearest asnwer.
 
Then, with:   top_artist = max(artists, key=artists.get)
              top_minutes = artists[top_artist] // 60

It saves as the variable top_artist, the max value it finds in the dictionary artists and gets the key artist.
then it takes the value of the top artist and uses float division again  to turn it into minutes.
