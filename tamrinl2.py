name="international"
frist_index=len(name)//14
print(name[frist_index])


mid_index=len(name)//2
print(name[mid_index])

last_index=len(name)-1
print(name[last_index])

print(name[frist_index]+name[mid_index]+name[last_index])


str1="Python"
str2="programing"
slice= str1[0:2] + str2 + str1[2:]
print(slice)

bradpitt="William Bradley Pitt (born December 18, 1963) is an American actor and film producer. In a film career spanning more than thirty-five years, Pitt has received numerous accolades, including two Academy Awards, two British Academy Film Awards, two Golden Globe Awards, two Primetime Emmy Awards, and one Volpi Cup. His films as a leading actor have grossed over $7.5 billion worldwide.[2][3]"
bradpitt=bradpitt.replace("," , " ")
bradpitt=bradpitt.replace("(" , " ")
bradpitt=bradpitt.replace(")" , " ")
bradpitt=bradpitt.replace("." , " ")
bradpitt=bradpitt.replace("-" , " ")
bradpitt=bradpitt.replace("[2]" , " ")
bradpitt=bradpitt.replace("[3]" , " ")
print(bradpitt.split())
print(len(bradpitt))
