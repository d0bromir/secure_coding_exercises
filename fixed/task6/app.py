def write_if_safe(path, content):
    with open(path, "x", encoding="utf-8") as file:
        file.write(content)
 
