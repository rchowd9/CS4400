from bs4 import BeautifulSoup
import requests
from collections import deque

def find_link_path(start_url, end_url, max_depth=5):
    visited = {start_url: None}
    queue = deque([(start_url, 0)])
    while queue:
        url, depth = queue.popleft()
        if depth > max_depth:
            continue
        try:
            soup = BeautifulSoup(requests.get(url).text, 'html.parser')
            for link in soup.find_all('a'):
                href = link.get('href')
                if href and href not in visited:
                    visited[href] = url
                    queue.append((href, depth + 1))
                    if href == end_url:
                        return build_path(visited, end_url)
        except:
            continue
    return None

def build_path(visited, end_url):
    path = []
    curr = end_url
    while curr is not None:
        path.append(curr)
        curr = visited[curr]
    return path[::-1]
