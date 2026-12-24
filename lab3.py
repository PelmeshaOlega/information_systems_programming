def extract_lines():
    with open("graph.txt") as f:
        return f.readlines()

def inheritance_or_aggregation(all_classes:list, class_name:str, work_mode:str):
    children = []
    try:
        for dependency in all_classes:
            trim_string = dependency.replace(" ", "")
            if (class_name in trim_string) and (work_mode in trim_string) and (class_name == trim_string[4]):
                    children.append(trim_string[0])
    except IndexError:
        return ["INPUT_ERROR"]
    return children

def check_for_dependencies(all_classes: list, class_name:str):
    inheritance:list = inheritance_or_aggregation(all_classes, class_name, "-->")
    aggregation:list = inheritance_or_aggregation(all_classes, class_name, "o->")
    return [class_name, inheritance, aggregation]

if __name__ == "__main__":
    print(check_for_dependencies(extract_lines(), "B"))
