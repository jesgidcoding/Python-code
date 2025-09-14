lives = 0
t = str(input("Input your name = "))

print("\nHi, and welcome "+t)
print("Please answer the following question;")
print("If you are ready, press 2")

x = int(input())
if x == 2:
    print("Then let's begin")
else:
  print("Goodbye, see you later.")

print("   "+"QUESTION 1"+"   ")
print("There is light at the end of the_____")
print("(A)-Road, (B)-Tunnel, (C)-Rainbow, (D)-River")

y = str(input()).lower()
if y == "b":
   print("You are correct!")
   lives += 1
else:
   print("You are incorrect, the correct answer is (B)-Tunnel")
   lives -= 1

print("press 2 for next question")
input()

print("   "+"QUESTION 2"+"   ")
print("How many days are in 6 Days")
print("(A)-6, (B)-7, (C)-8, (D)-9")

z = str(input()).lower()
if z == "a":
   print("You are correct!")
   lives += 1
else:
   print("You are incorrect, the correct answer is (A)-6")
   lives -= 1

print("Press 2 for next question")
input()

print("What is the name of the fastest man alive")
print("(A)-Zoom, (B)-Nora, (C)-Flash, (D)-Reversed Flash")

p = str(input()).lower()
if p == "c":
   print("You are correct!")
   lives += 1
else:
   print("You are incorrect, the correct answer is (C)-Flash")
   lives -= 1

print("Press 2 for the next question")
input()

print("   "+"QUESTION 4"+"   ")
print("Which colour is associated with an alien?")
print("(A)-White, (B)-Green, (C)-Blue, (D)- Red")

q = str(input()).lower()
if q == "b":
   print("You are correct!")
   lives += 1
else:
   print("You are incorrect, the correc answer is (B)-Green")
   lives -= 1

print("Press 2 for next question")
input()

print("   "+"QUESTION 5"+"   ")
print("How many days are there in February")
print("(A)-30, (B)- 31, (C)-28, (D)-29")

r = str(input()).lower()
if r == "c":
   print("You are correct!")
   lives += 1
else:
   print("You are incorrect, the correct answer is (C)-28")
   lives -= 1

print("Press 2 for next question ")
input()

print("   "+"QUESTION 6"+"   ")
print("What are dog commonly known to bury in the backyard?")
print("(A)-Hat, (B)-Shoe, (C)-Bone, (D)-Keys")

v = str(input()).lower()
if v == "c":
   print("You are correct!")
   lives += 1
else:
   print("You are incorrect, the correct answer is (C)-Bone")
   lives -= 1

print("Press 2 for the next question")
input()

print("   "+"QUESTION 7"+"   ")
print("How many continent are there in the world?")
print("(A)-6, (B)-7, (C)-8, (D)-9")

w = str(input()).lower()
if w == "b":
   print("You are correct!")
   lives += 1
else:
   print("You are incorrect, the correct answert is (C)-7")
   lives -= 1

print("Press 2 for next qeustion")
input()

print("   "+"QUESTION 8"+"   ")
print("What movie monster was seen swinging from empire state building")
print("(A)-Godzilla, (B)-Mecha godzilla, (C)-King Kong, (D)-Spider man")

f = str(input()).lower()
if f == "c":
   print("You are correct!")
   lives += 1
else:
   print("You are incorrect, the correct answer is (C)-King Kong")
   lives -= 1

print("Press 2 for next question")
input()

print("   "+"QUESTION 9"+"   ")
print("Which of these gems is red in colour")
print("(A)-Topaz, (B)-Sapphire, (C)-Ruby, (D)-Emerald")

g = str(input()).lower()
if g == "c":
   print("You are correct!")
   lives += 1
else:
   print("You are incorrect, the correct answer is (C)-Ruby")
   lives -= 1

print("Press 2 for next question")
input()

print("   "+"QUESTION 10"+"   ")
print("Which bird can hover like a helicopter")
print("(A)-Eagle, (B)-Hawk, (C)-Turkey, (D)-HummingBird")

h = str(input()).lower()
if h == "d":
   print("You are correct!")
   lives += 1
else:
   print("You are incorrect, the correct answer is (D)-HummingBird")
   lives -= 1

print("Congratulation you have completed the Examination, \n"+t)

print(f"You scored {lives} points out of 10 points\n")

print("Goodbye, Make sure to visit www.JesGidquestion.com for another Examination")
