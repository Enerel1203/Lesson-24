numbers=[4, 5, 6, 7, 8, 9]

even= [x for x in numbers if x%2==0]
odd= [x for x in numbers if x%2!=0]

print("The even numbers are:", even)
print("The odd numbers are:", odd)