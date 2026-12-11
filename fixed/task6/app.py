def write_if_safe(path, content):
    with open(path, 'x') as f:
        f.write(content)
