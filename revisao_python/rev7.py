
l1 = {1,2,3,3,4,5,6,6,7,'Luiz','Otavio','Otavio'}
l2 = list(l1)

# print(l2)
# print(l1)

s1 = {1,2,3,4,5,6}
s2 = {5,6,7,8,9,10,11}
s3 = s1 | s2
s4 = s1 & s2
s5 = s1.symmetric_difference(s2)
print(f's3 = {s3}')
print(f's4 = {s4}')
print(f'symmetric_difference = {s5}')

