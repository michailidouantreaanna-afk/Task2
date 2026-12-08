total_seconds = 0
artists = {}

with open("C:/Users/antmi/Downloads/plays.txt", "r") as file:
    for line in file:
        parts = line.split("|")

        artist = parts[1].strip()
        seconds = int(parts[-1].strip())

    

        if artist in artists:
            artists[artist] += seconds
        else:
            artists[artist] = seconds

top_artist = max(artists, key=artists.get)
top_minutes = artists[top_artist] // 60






second_seconds = sorted(artists.values())[-2]
second_minutes = second_seconds // 60

key= None

for k,v in artists.items():
    if v == second_seconds:
       key = k
       break

second_artist= key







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






print("1. ", top_artist + ":", top_minutes, "min")
print("2. " ,second_artist + ":", second_minutes, "min")
print("3. ", third_artist + ":", third_minutes, "min")
print("4. ", fourth_artist + ":" , fourth_minutes, "min")
print("5. ", fifth_artist + ":", fifth_minutes, "min")
