class string :
    def __init__(self) :
        self.str1 = ' '
        self.str2 = ()
        self.str3 = ()
    def get_string(self) :
        self.str1 = input('Enter a sentence : ')
    def list1(self) :
        self.str2 = list(self.str1.split())
    def reverse(self) :
        self.str3 = list(reversed(self.str2))
    def display(self) :
        self.sentence = ' '.join(self.str3)
        print('The reversed sentence :',self.sentence)
s = string()
s.get_string()
s.list1()
s.reverse()
s.display()