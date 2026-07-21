with open('sw_manual.txt', 'r', encoding='utf-8') as f:
    content = f.read()
    content_list = content.splitlines()
    print(content_list)

updated_content = []

for line in content_list:
    try:
        if int(line.strip()):
            pass
    except ValueError:
        updated_content.append(line)

updated_content = '\n'.join(updated_content)
print(updated_content)
print(len(updated_content))

with open('sw_manual_filtered.txt', 'w', encoding='utf-8') as f:
    f.write(updated_content)
    
