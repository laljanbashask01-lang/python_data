""
 
from ddgs import DDGS
 
def search(query, max_results=5):
    results = DDGS().text(query, max_results=max_results)
    for i, r in enumerate(results, 1):
        print(f"\n{i}. {r['title']}")
        print(f"   {r['href']}")
        print(f"   {r['body']}")
 
if __name__ == "__main__":
    while True:
        q = input("\nAsk me anything (or 'quit'): ")
        if q.lower() in ("quit", "exit"):
            break
        search(q)