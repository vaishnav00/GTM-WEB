import os
import re
import urllib.request
from html.parser import HTMLParser

BASE_URL = 'https://www.veliko.ai'
WORKSPACE = r'c:\Users\VaishnavSChandran\Desktop\GTM WEB'

files_to_parse = [
    r'C:\Users\VaishnavSChandran\.gemini\antigravity\brain\00574a1e-8465-4867-805b-0433e3c4febf\.system_generated\steps\12\content.md',
    r'C:\Users\VaishnavSChandran\.gemini\antigravity\brain\00574a1e-8465-4867-805b-0433e3c4febf\.system_generated\steps\13\content.md',
    r'C:\Users\VaishnavSChandran\.gemini\antigravity\brain\00574a1e-8465-4867-805b-0433e3c4febf\.system_generated\steps\14\content.md',
    r'C:\Users\VaishnavSChandran\.gemini\antigravity\brain\00574a1e-8465-4867-805b-0433e3c4febf\.system_generated\steps\15\content.md',
    r'C:\Users\VaishnavSChandran\.gemini\antigravity\brain\00574a1e-8465-4867-805b-0433e3c4febf\.system_generated\steps\16\content.md'
]

class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            for attr, value in attrs:
                if attr == 'href' and value:
                    self.links.add(value)

all_links = set()
for file_path in files_to_parse:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            # Find the start of the HTML content (skip markdown metadata)
            html_start = content.find('<')
            if html_start != -1:
                content = content[html_start:]
            parser = LinkParser()
            parser.feed(content)
            all_links.update(parser.links)
    except Exception as e:
        print(f"Error reading {file_path}: {e}")

target_prefixes = ('/blog/', '/skills/', '/tools/', '/mcps/')
valid_links = []
for link in all_links:
    if link.startswith(target_prefixes) and link not in target_prefixes:
        # Ignore external links or anchor links if they somehow start with it
        if not link.startswith('http'):
            valid_links.append(link)

print(f"Found {len(valid_links)} subpages to fetch.")

for link in valid_links:
    url = BASE_URL + link
    print(f"Fetching {url}...")
    
    # create directory
    local_path = os.path.join(WORKSPACE, link.strip('/'))
    os.makedirs(local_path, exist_ok=True)
    
    # target file
    file_path = os.path.join(local_path, 'index.html')
    
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            html = response.read().decode('utf-8')
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(html)
        print(f"  -> Saved to {file_path}")
    except Exception as e:
        print(f"  -> Error fetching {url}: {e}")

# Also let's make sure the index pages themselves are saved properly
index_map = {
    '/blog/': files_to_parse[1],
    '/skills/': files_to_parse[2],
    '/tools/': files_to_parse[3],
    '/mcps/': files_to_parse[4]
}

for link, path in index_map.items():
    local_dir = os.path.join(WORKSPACE, link.strip('/'))
    os.makedirs(local_dir, exist_ok=True)
    file_path = os.path.join(local_dir, 'index.html')
    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
            html_start = content.find('<!DOCTYPE html>')
            if html_start != -1:
                content = content[html_start:]
            with open(file_path, 'w', encoding='utf-8') as out_f:
                out_f.write(content)
        print(f"Saved {link} index to {file_path}")
    except Exception as e:
        print(f"Error saving {link} index: {e}")

print("Done.")
