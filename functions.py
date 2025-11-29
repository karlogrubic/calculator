def addition(x, y):
  return x + y

def subtraction(x, y):
  return x - y

def multiplication(x, y):
  return x * y

def division(x, y):
  if y == 0:
    return "Zero can not be used as a root"
  return x / y

def potentiation(x, y):
  return x ** y

def rooting(x, y):
  if y == 0:
    return "Zero can not be used as a root"
  return x ** (1 / y)

def int_div(x, y):
  if y == 0:
    return "Zero can not be used as a root"
  return x // y

def rem_int_div(x, y):
  if y == 0:
    return "Zero can not be used as a root"
  return x % y
