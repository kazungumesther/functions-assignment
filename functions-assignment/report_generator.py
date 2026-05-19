def calculate_average(backend,frontend,design):
    return(backend+frontend+design)/3


def get_grade(average):
    if average >=80:
       return 'A' 
    elif average>=70:
        return 'B' 
    elif average>=60:
        return 'C'
    elif average>=50:
        return 'D'
    else:
        return'E'
        

def generate_report(name,backend,frontend,design):

    average=calculate_average(backend,frontend,design)

    grade=get_grade(average)

    return{
        'name':name,
        'Backend':backend,
        'Frontend':frontend,
        'Design':design,

        'Average':int(average),

        'grade':grade
    }
def main():

    name= int(input("Enter student name:"))
    backend=int(input("Enter backend marks:"))
    frontend=int(input("Enter frontend marks:"))
    design=int(input("Enter design marks:"))

    

    student_report=generate_report(name,backend,frontend,design)
    print("\nOutput:")
    print(student_report)
    
    
