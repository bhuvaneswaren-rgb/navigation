import streamlit as st
import heapq
from collections import deque

campus_graph = {
    'alpha block': {'beta block': 50, 'delta block': 55, 'zeta block': 100, 'canteen': 60, 'ground': 55},
    'beta block': {'alpha block': 50, 'delta block': 10, 'zeta block': 40, 'canteen': 30, 'ground': 10},
    'delta block': {'alpha block': 55, 'beta block': 10, 'zeta block': 30, 'canteen': 10, 'ground': 15},
    'zeta block': {'alpha block': 100, 'beta block': 40, 'delta block': 30, 'canteen': 20, 'ground': 15},
    'canteen': {'alpha block': 60, 'beta block': 30, 'delta block': 10, 'zeta block': 20, 'ground': 30},
    'ground': {'alpha block': 55, 'beta block': 10, 'delta block': 15, 'zeta block': 15, 'canteen': 30}
}

normalized_graph = {k.lower(): {nk.lower(): v for nk, v in v.items()} for k, v in campus_graph.items()}

def dijkstra(graph, start, end):
    queue = [(0, start, [])]
    visited = set()
    
    while queue:
        (cost, node, path) = heapq.heappop(queue)
        if node in visited:
            continue
        visited.add(node)
        path = path + [node]
        
        if node == end:
            return (cost, path)
            
        for neighbor, weight in graph[node].items():
            if neighbor not in visited:
                heapq.heappush(queue, (cost + weight, neighbor, path))
                
    return (float("inf"), [])

def bfs(graph, start, end):
    queue = deque([(start, [start])])
    visited = set()
    
    while queue:
        (node, path) = queue.popleft()
        if node == end:
            return path
        visited.add(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append((neighbor, path + [neighbor]))
                visited.add(neighbor)
                
    return []

st.set_page_config(page_title="Campus Navigation System", layout="centered")

st.title("Campus Navigation System")
st.markdown("Find the optimal route across university facilities using Dijkstra and BFS.")
st.markdown("---")

locations = sorted([k.title() for k in normalized_graph.keys()])

col1, col2 = st.columns(2)

with col1:
    start_loc = st.selectbox("Select Start Location:", locations, index=0)

with col2:
    end_loc = st.selectbox("Select Destination:", locations, index=len(locations)-1)

st.markdown("###")

if st.button("Find Optimal Routes", type="primary"):
    start = start_loc.lower()
    end = end_loc.lower()
    
    if start == end:
        st.warning("You are already at your destination!")
    else:
        st.subheader("Optimal Distance Route (Dijkstra's Algorithm)")
        cost, path_dijkstra = dijkstra(normalized_graph, start, end)
        
        if path_dijkstra:
            formatted_dijkstra_path = " -> ".join([p.title() for p in path_dijkstra])
            st.metric(label="Total Distance", value=f"{cost} meters")
            st.info(f"Path: {formatted_dijkstra_path}")
        else:
            st.error("No path found using Dijkstra's algorithm.")
            
        st.markdown("---")
        
        st.subheader("Fewest Steps Route (Breadth-First Search)")
        path_bfs = bfs(normalized_graph, start, end)
        
        if path_bfs:
            formatted_bfs_path = " -> ".join([p.title() for p in path_bfs])
            steps = len(path_bfs) - 1
            st.metric(label="Total Steps", value=f"{steps} steps")
            st.success(f"Path: {formatted_bfs_path}")
        else:
            st.error("No path found using BFS algorithm.")