with open('all.md', 'r') as f:
    contents = f.read().split('\n-----\n')

for page in contents:
    title = page.split('\n')[1].lower().replace(' ', '_')
    with open('tmp/{}.md'.format(title), 'w') as f:
        f.write(page)
