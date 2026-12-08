# Task2  (LESS CONFUSING TO READ IN CODE)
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

it saves as the top_artist variable the max value it finds in the dictionary artists and gets the key artist.
then it takes the value of the top artist and uses float division again  to turn it into minutes.

Then, with:   second_seconds = sorted(artists.values())[-2]
              second_minutes = second_seconds // 60
it finds the second artist seconds by creating a sorted copy of the dictionary artists and takes the penultimate value and then turns it into minutes with the float division

Then with: key= None
for k,v in artists.items():
    if v == second_seconds:
       key = k
       break

second_artist= key

It sets the key as none and then it checks the items of the dictionary artists, and if the value in any of the pairs is the same as the seconds of the second aritst it sets the key as that values key.
After by "break" it stops the process immediately after it finds it. It then creates the value second_artist and sets it as the key.

Then for all of:
third_seconds = sorted(artists.values())[-3]
third_minutes = third_seconds //60

key = None
for k,v in artists.items():
    if v == third_seconds:
        key = k
        break

third_artist = key


fourth_seconds = sorted(artists.values())[-4]
fourth_minutes = fourth_seconds // 60

key = None
for k,v in artists.items():
    if v == fourth_seconds:
        key = k
        break

fourth_artist = key


fifth_seconds = sorted(artists.values())[-5]
fifth_minutes = fifth_seconds // 60

key = None
for k,v in artists.items():
    if v == fifth_seconds:
        key = k
        break

fifth_artist = key

It repeats the process making the numerical changes for the third,fourth and fifth top artist.

Finally, with:
print("1. ", top_artist + ":", top_minutes, "min")
print("2. " ,second_artist + ":", second_minutes, "min")
print("3. ", third_artist + ":", third_minutes, "min")
print("4. ", fourth_artist + ":" , fourth_minutes, "min")
print("5. ", fifth_artist + ":", fifth_minutes, "min")

it prints the top artist and their minutes in the way that we want them to be showed.
