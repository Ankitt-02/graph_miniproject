# Graph Analytics and Algorithm Visualizer

A Python Streamlit application that analyzes graph datasets and visualizes graph algorithms interactively.

## Features

- **Load Dataset**: Upload a CSV file with `source` and `target` columns, or use the built-in example dataset.
- **Graph Algorithms**:
  - BFS (Breadth-First Search) traversal
  - DFS (Depth-First Search) traversal
  - Shortest Path using Dijkstra's algorithm
- **Graph Metrics**:
  - Number of nodes and edges
  - Graph density
  - Degree centrality
  - Average degree, diameter, average shortest path length
  - Connected components
- **Interactive Visualization**: Color-coded matplotlib graph showing traversal order and highlighted paths.

## Project Structure

```
graph-analytics/
│
├── data/
│   └── dataset.csv            # Example dataset (11 nodes, 17 edges)
│
├── algorithms/
│   ├── bfs.py                 # Breadth-First Search implementation
│   ├── dfs.py                 # Depth-First Search implementation
│   └── shortest_path.py       # Dijkstra's algorithm implementation
│
├── analytics/
│   └── metrics.py             # Graph metrics computation
│
├── visualization/
│   └── graph_visualizer.py    # Matplotlib graph visualizer
│
├── app.py                     # Streamlit application entry point
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Requirements

- Python 3.8+
- networkx
- pandas
- matplotlib
- streamlit

## Installation

```bash
pip install -r requirements.txt
```

## Running the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

## CSV Format

Your CSV file must contain at least these two columns:

| source | target |
|--------|--------|
| A      | B      |
| A      | C      |
| B      | D      |

## Usage

1. Upload your CSV or use the built-in example dataset.
2. Select an algorithm (BFS, DFS, or Shortest Path).
3. Choose a start node (and target node for Shortest Path).
4. Click **Run Algorithm** to see the result.
5. View the traversal order and highlighted graph visualization.
6. Inspect graph metrics in the right panel.
# graph_miniproject
