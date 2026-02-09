import pickle
outfile = open('datastore.dat', 'ab')
datastore2 ={}
datastore2['retail'] = [{'room-number': 105, 'use': 'closet', 'sq-ft': 50, 'price': 75}]
pickle.dump(datastore2, outfile)

outfile.close()

infile = open('datastore.dat', 'rb')
datastore = pickle.load(infile)

print(datastore)

