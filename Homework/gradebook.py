def average(a: list) -> list[float | None]:
    temp = []
    
    for _, marks in a:
        if marks:
            avg = round(float(sum(marks)/len(marks)),2)
            temp.append(avg)
        else:
            temp.append(None)
            
    return temp

def grade(avg: list) -> list[str]:
    grades = []
    for i in avg:
        if not i:
            grades.append("N/A")
        elif i >= 80:
            grades.append("A")
        elif i < 80 and i >= 65:
            grades.append("B")
        elif i < 65 and i >= 50:
            grades.append("C")
        elif i < 50 and i >=40:
            grades.append("D")
        else:
            grades.append("F")

    return grades

def report(a:list) -> str:
    
    report = ""
    
    for name,mark in a:
        if mark:
            report += f"{name} = {mark}\n"
        else:
            report += f"{name} = {None}\n"
    return report

