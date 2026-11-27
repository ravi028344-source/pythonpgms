class Graduation:#super class
    def __init__(self,degree_name,duration):
        self.degree_name=degree_name
        self.duration=duration
    def get_details(self):
        return f'Degree details:\n{self.degree_name}\n{self.duration}'
class Engineering(Graduation):
    def __init__(self,degree_name,duration,branch,university):
        super().__init__(degree_name,duration)
        self.branch=branch
        self.university=university
    '''
    def get_details(self):
        return f'Engineering details:\n{self.degree_name}\n{self.duration}\n{self.branch}\n{self.university}'
'''
#creating object for child class
eng1=Engineering('Btech',4,'civil','JNTU')
print(eng1.get_details())
    