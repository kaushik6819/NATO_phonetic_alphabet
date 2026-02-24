import pandas as pd 
file_path = "nato_phonetic_alphabet.csv"
df = pd.read_csv(file_path)

phonetic_dict= {}
for (index,row) in df.iterrows():
    phonetic_dict[row["letter"]]=row["code"]

word = input("Enter a word: ").upper()
output_list = []

for i in word:
    output_list.append(phonetic_dict[i])

print(output_list)
    
