import os
import json
from duckduckgo_search import DDGS

HISTORY_FILE = os.path.join(os.path.dirname(__file__), 'history.json')

DEFAULT_TOPICS = [
    "Mastering Two Pointers in DSA",
    "Sliding Window Algorithm Explained",
    "Dynamic Programming vs Memoization",
    "Graph BFS vs DFS in 60 Seconds",
    "Fast Fast I/O Tricks in Python & C++",
    "Understanding Big O Notation Easily",
    "Top 3 Interview Coding Patterns",
    "Invert a Binary Tree in 3 Lines",
    "LRU Cache Design Interview Question",
    "Dijkstra Shortest Path Algorithm Intuition"
]

def load_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return []
    return []

def save_history(history):
    with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
        json.dump(history, f, indent=2, ensure_ascii=False)

def get_next_topic():
    history = load_history()
    
    # Try fetching fresh trending topics via DDG
    candidates = []
    try:
        with DDGS() as ddgs:
            results = ddgs.text("DSA coding interview problem site:leetcode.com", max_results=5)
            for r in results:
                title = r.get('title', '').strip()
                if title and title not in history:
                    candidates.append(title)
    except Exception as e:
        print(f"DDG search warning: {e}")

    # Fallback to default list
    for t in DEFAULT_TOPICS:
        if t not in history and t not in candidates:
            candidates.append(t)

    if not candidates:
        # Reset history if all exhausted
        history = []
        candidates = DEFAULT_TOPICS

    selected_topic = candidates[0]
    history.append(selected_topic)
    save_history(history)
    
    print(f"[TopicFinder] Selected fresh topic: {selected_topic}")
    return selected_topic

if __name__ == "__main__":
    print(get_next_topic())
