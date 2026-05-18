# creating a list containing numbers from 1 to 10
l1 =[1,2,3,4,5,6,7,8,9,10]
print(f"Original_list:{l1}")
# using list indexing to print 1st 5 numbers from the original list
First_5_elements = l1[0:5]
print(f"Extracted_first_five_elements:{First_5_elements}")
# using reversed list indexing to print last 5 numbers from the above list
Reversed_list = First_5_elements[5::-1]
print(f"Reversed_extracted_list:{Reversed_list}")