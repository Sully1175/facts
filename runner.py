# import csv

from band import Band

# artists = []
# with open('Bands.csv', newline='', encoding='utf-8') as csvfile:
#     band_data = csv.reader(csvfile)
#     for row in band_data:
#         if row:
#             band=Band(row[0])
#             artists.append(band)



# for artist in artists:
#     print(artist.name)
band_A=Band('Inspiral Carpets', 1982)
print(band_A.name)
print(band_A.year_formed)
print(band_A.is_active)
print(band_A.members)

band_A.split_up()
print(band_A.is_active)

band_A.reunite()
print(band_A.is_active)

band_A.add_member(name='Stephen Holt')
band_A.add_member(name='Clint Boon')
band_A.add_member(name='Martyn Walsh')
band_A.add_member(name='Graham Lambert')
print(band_A.members)