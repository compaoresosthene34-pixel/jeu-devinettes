import random

secret = random.randint(1, 10)
essai = 0
essais = 0

while essai != secret:
  essai = int(input("devine le nombre entre 1 et 10:"))
  essais = essais + 1
  if essai < secret:
     print("trop petit")
  elif essai > secret:
        print("trop grand")
  
print("bravo tu as trouvé en", essais, "essais!")