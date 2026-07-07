class A:

   a=20
   def value(self):
      print("number")


class B(A):
  b=12
  def value_1(self):
      print("mange")

class C(B):
   c=6
  #def value_2(self):
   # print("large")


obj =C()
print(obj.a)
print(obj.b)
print(obj.c)
obj.value()
obj.value_1()
#obj.value_2()

