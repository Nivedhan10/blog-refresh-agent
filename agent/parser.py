import re

def parse_blog(content: str):
    sections = re.split(r'\n## ', content)
    parsed = []

    for sec in sections:
        lines = sec.strip().split('\n')
        title = lines[0].replace('# ', '')
        body = '\n'.join(lines[1:])
        links = re.findall(r'(https?://\S+)', body)

        parsed.append({
            "title": title,
            "body": body,
            "links": links
        })

    return parsed
