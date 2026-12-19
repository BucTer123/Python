import os
from art import text2art
def main():
	print(text2art("PKP!"))
	f = input("From :")
	t = input("To :")

	if (f == t):
		print("by foot :)")
	elif (f == "rawicz".lower() and t == "poznan glowny".lower()):
		print("1: PKP InterCity (Rawicz->Poznan Glowny) 460 'Baltic Express (PX93)' Rawicz: platform 1; Poznan Glowny: platform 3; (00:06->00:58)\n")
		print("2: PKP InterCity (Rawicz->Poznan Glowny) 430 'Ursa' Rawicz: platform 1; Poznan Glowny: platform 5; (01:29->02:22)\n")
		print("3: PKP KolejeWielkopolskie (Rawicz->Poznan Glowny) 70837 PKM1/PKM4 Rawicz: platform 2; Poznan Glowny: platform 2; (04:06->05:30)\n")
		print("4: PKP InterCIty (Rawicz->Poznan Glowny) IC 68172 'JAMNO (P40)' Rawicz: platform 1; Poznan Glowny: platform 7; (04:24->05:16)\n")
		print("5: PKP POLREGIO + PKP KolejeDolnoslaskie (Rawicz->Leszno) 67111 KD SPRINTER SKRZAT Rawicz:platform 1; Leszno: platform 6; (04:34->04:55) + (Leszno->Poznan Glowny) POLREGIO 77751 PKM 1 Leszno: platform 3; Poznan Glowny: platform 7; (05:08->06:18) \n")
		print("6: PKP KolejeWielkopolskie + PKP KolejeWielkopolskie (Rawicz->Leszno) KW 70293 Rawicz: platform 2; Leszno: platform 2; (05:10->05:35) + (Leszno->Poznan Glowny) KWsP 77127 Leszno: platform 2; Poznan Glowny platform 11; (06:04->06:53)\n")
		print("7: PKP InterCity (Rawicz->Poznan Glowny) 6500 'LEDNICA (P03)' Rawicz: platform 1; Poznan Glowny: platform 3; (05:37->06:29)\n")
		print("8: PKP KolejeWielkopolskie (Rawicz->Poznan Glowny) 77439 PKM 1 Rawicz: platform 2; Poznan Glowny: 7 platform; (05:49->07:18)\n")
		print("9: PKP InterCity (Rawicz->Poznan Glowny) 6813 'BOSMAN (P10)' Rawicz: platform 1; Poznan Glowny: platform 10; (06:31->07:29)\n")
		print("10: PKP InterCity (Rawicz->Poznan Glowny) 6810 'MEKRKURY (P31)' Rawicz: platform 1; Poznan Glowny: platform 8; (06:38->07:33)\n")
		print("11: PKP POLREGIO (Rawicz->Poznan Glowny) 77705 PKM 1 Rawicz: platform 2; Poznan Glowny: platform 7; (06:47->08:16)\n")
		print("12: PKP KolejeDolnoslaskie + PKP InterCity (Rawicz->Leszno) KD 67209 Rawicz: platform 1; Leszno: platform 6; (07:22->07:41) + IC 6504 'MIESZKO (PX93)' Leszno: platform 2; Poznan Glowny: platform 3; (07:47->08:20)\n")
		print("13: PKP InterCity (Rawicz->Poznan Glowny) IC 6114 'MAMRY (P06)' Rawicz: platform 1; Poznan Glowny: platform 8; (07:47->08:40)\n")
		print("14: PKP InterCity (Rawicz->Poznan Glowny) IC 3816 'GWAREK (P40)' Rawicz: platform 1; Poznan Glowny: platform 10; (08:37->09:30)\n")
		print("15: PKP InterCity (Rawicz->Poznan Glowny) IC 45110 'HEWELIUSZ (P03)' Rawicz: platform 1; Poznan Glowny: platform 1; (09:35->10:29)\n") 
		print("16: PKP POLREGIO (Rawicz->Poznan Glowny) PR 79501 PKM Rawicz: platform 2; Poznan Glowny: platform 7; (09:49->11:18)\n")
		print("17: PKP InterCity (Rawicz->Poznan Glowny) IC 38104 'MALCZEWSKI (P10)' Rawicz: platform 1; Poznan Glowny: platform 10; (10:34->11:29)\n")
		print("18: PKP POLREGIO (Rawicz->Poznan Glowny) PR 67151 'KOCIE GORY' Rawicz: platform 1; Poznan Glowny: platform 7; (11:10->12:25)\n")
		print("19: PKP KolejeDolnoslaskie + PKP KolejeWielkopolskie (Rawicz->Leszno) KD 67115 'SPRINTER LOTNIK' Rawicz: platform 1; Leszno platform 6; + KW 77499 (Leszno->Poznan Glowny) Leszno: platform 3; Poznan Glowny: platform 3;\n")
		print("20: PKP InterCity (Rawicz->Poznan Glowny) IC 3806 'ZEFIR' Rawicz: platform 1; Poznan Glowny platform 8; (12:37->13:29)\n")
		print("21: PKP POLREGIO (Rawicz->Poznan Glowny) PR 79503 PKM1 Rawicz: platform 2; Poznan Glowny: platform 7; (12:49->14:18)\n")
		print("22: PKP InterCity (Rawicz->Poznan Glowny) IC 45112 'ARTUS (P03)' Rawicz: platform 1; Poznan Glowny: platform 3; \n")
