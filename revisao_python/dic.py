"""l1 = [1,2,3,4,5,7]
l2 = [x*2 for x in l1]
print(l2)
"""

# lista = list(range(10))
# print(lista)

import sys
import time

l1 = [x for x in range(10000)]
lista = (x for x in range(10000))


print(sys.getsizeof(l1))
print(sys.getsizeof(lista))
print(next(lista))
print(next(lista))
print(next(lista))

print(next(lista))
print(next(lista))

print(sys.getsizeof(lista))


