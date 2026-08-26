import calculator


result = calculator.add(3,5)
print(result)

import calculator as c

result = c.add(3,5)
print(result)

from calculator import add, subtract

result = add(3,5)
print (result)