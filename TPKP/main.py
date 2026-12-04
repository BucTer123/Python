import os
from art import text2art
def main():
	print(text2art("PKP!"))
	f = input("From :")
	t = input("To :")

	if (f == t):
		print("by foot :)")
	elif (f == "rawicz".lower() and t == "poznan glowny".lower()):
		print("1: PKP InterCity (Rawicz->Poznan Glowny) 460 'Baltic Express' Rawicz: platform 1; Poznan Glowny: platform 3;\n")
		print("2: PKP InterCity (Rawicz->Poznan Glowny) 430 'Ursa' Rawicz: platform 1; Poznan Glowny: platform 5;\n")
		print("3: PKP KolejeWielkopolskie (Rawicz->Poznan Glowny) 70837 PKM1/PKM4 Rawicz: platform 2; Poznan Glowny: platform ")