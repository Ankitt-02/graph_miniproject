import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st
import pandas as pd
import networkx as nx
import io

from algorithms.bfs import bfs_traversal
from algorithms.dfs import dfs_traversal
from algorithms.shortest_path import dijkstra_shortest_path
from analytics.metrics import compute_graph_metrics
from visualization.graph_visualizer import visualize_graph

st.set_page_config(
    page_title="Graph Analytics & Algorithm Visualizer",
    page_icon="🕸️",
    layout="wide",
)

st.title("🕸️ Graph Analytics & Algorithm Visualizer")
st.markdown(
    "Upload a CSV dataset with `source` and `target` columns to analyze and visualize graph algorithms."
)

st.sidebar.header("⚙️ Configuration")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV Dataset",
    type=["csv"],
    help="CSV must contain 'source' and 'target' columns.",
)

use_example = st.sidebar.checkbox("Use example dataset", value=True)

graph = None
df = None

example_path = os.path.join(os.path.dirname(__file__), "data", "dataset.csv")

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        if "source" not in df.columns or "target" not in df.columns:
            st.error("CSV must have 'source' and 'target' columns.")
            df = None
        else:
            st.sidebar.success(f"Loaded {len(df)} edges from uploaded file.")
    except Exception as e:
        st.error(f"Error reading file: {e}")
elif use_example and os.path.exists(example_path):
    df = pd.read_csv(example_path)
    st.sidebar.info("Using built-in example dataset.")

if df is not None:
    graph = nx.from_pandas_edgelist(df, source="source", target="target")

if graph is not None:
    node_list = sorted(graph.nodes())

    st.sidebar.markdown("---")
    algorithm = st.sidebar.selectbox(
        "Select Algorithm",
        ["BFS (Breadth-First Search)", "DFS (Depth-First Search)", "Shortest Path (Dijkstra)"],
    )

    start_node = st.sidebar.selectbox("Select Start Node", node_list)

    target_node = None
    if algorithm == "Shortest Path (Dijkstra)":
        target_node = st.sidebar.selectbox(
            "Select Target Node",
            [n for n in node_list if n != start_node],
        )

    run_btn = st.sidebar.button("▶ Run Algorithm", type="primary", use_container_width=True)

    col1, col2 = st.columns([2, 1])

    with col2:
        st.subheader("📊 Graph Metrics")
        with st.spinner("Computing metrics..."):
            metrics = compute_graph_metrics(graph)

        st.metric("Nodes", metrics["num_nodes"])
        st.metric("Edges", metrics["num_edges"])
        st.metric("Density", f"{metrics['density']:.4f}")
        st.metric("Avg Degree", f"{metrics['average_degree']:.2f}")
        st.metric(
            "Connected",
            "✅ Yes" if metrics["is_connected"] else "❌ No",
        )
        st.metric("Components", metrics["num_connected_components"])

        if metrics["diameter"] is not None:
            st.metric("Diameter", metrics["diameter"])
        if metrics["average_shortest_path_length"] is not None:
            st.metric("Avg Path Length", f"{metrics['average_shortest_path_length']:.3f}")

        st.markdown("---")
        st.subheader("🔢 Degree Centrality (Top 5)")
        centrality = metrics["degree_centrality"]
        top_centrality = sorted(centrality.items(), key=lambda x: x[1], reverse=True)[:5]
        centrality_df = pd.DataFrame(top_centrality, columns=["Node", "Centrality"])
        centrality_df["Centrality"] = centrality_df["Centrality"].round(4)
        st.dataframe(centrality_df, use_container_width=True, hide_index=True)

    with col1:
        traversal_order = None
        shortest_path_nodes = None
        algo_result_label = ""
        result_info = None

        if run_btn:
            try:
                if algorithm == "BFS (Breadth-First Search)":
                    traversal_order = bfs_traversal(graph, start_node)
                    algo_result_label = f"BFS Traversal from node **{start_node}**"
                    result_info = {
                        "type": "traversal",
                        "order": traversal_order,
                        "label": "BFS Traversal Order",
                    }

                elif algorithm == "DFS (Depth-First Search)":
                    traversal_order = dfs_traversal(graph, start_node)
                    algo_result_label = f"DFS Traversal from node **{start_node}**"
                    result_info = {
                        "type": "traversal",
                        "order": traversal_order,
                        "label": "DFS Traversal Order",
                    }

                elif algorithm == "Shortest Path (Dijkstra)":
                    result = dijkstra_shortest_path(graph, start_node, target_node)
                    shortest_path_nodes = result["path"]
                    algo_result_label = f"Shortest path from **{start_node}** to **{target_node}**"
                    result_info = {
                        "type": "shortest_path",
                        "path": shortest_path_nodes,
                        "length": result["length"],
                        "label": "Shortest Path",
                    }

                st.session_state["traversal_order"] = traversal_order
                st.session_state["shortest_path_nodes"] = shortest_path_nodes
                st.session_state["algo_result_label"] = algo_result_label
                st.session_state["result_info"] = result_info
                st.session_state["start_node"] = start_node
                st.session_state["target_node"] = target_node

            except ValueError as e:
                st.error(str(e))

        traversal_order = st.session_state.get("traversal_order", None)
        shortest_path_nodes = st.session_state.get("shortest_path_nodes", None)
        algo_result_label = st.session_state.get("algo_result_label", "")
        result_info = st.session_state.get("result_info", None)
        s_node = st.session_state.get("start_node", start_node)
        t_node = st.session_state.get("target_node", target_node)

        viz_title = "Graph Overview"
        if algo_result_label:
            viz_title = algo_result_label.replace("**", "")

        fig = visualize_graph(
            graph,
            traversal_order=traversal_order,
            shortest_path=shortest_path_nodes,
            title=viz_title,
            highlight_start=s_node if result_info else None,
            highlight_end=t_node if (result_info and result_info.get("type") == "shortest_path") else None,
        )
        st.subheader("🖼️ Graph Visualization")
        st.pyplot(fig)

        if result_info:
            st.markdown("---")
            if result_info["type"] == "traversal":
                st.subheader(f"📋 {result_info['label']}")
                order = result_info["order"]
                order_display = " → ".join(str(n) for n in order)
                st.info(f"**Traversal Order:** {order_display}")

                order_df = pd.DataFrame(
                    {"Step": range(1, len(order) + 1), "Node": order}
                )
                st.dataframe(order_df, use_container_width=True, hide_index=True)

            elif result_info["type"] == "shortest_path":
                st.subheader(f"📋 {result_info['label']}")
                path = result_info["path"]
                length = result_info["length"]
                if path:
                    path_display = " → ".join(str(n) for n in path)
                    st.success(f"**Path:** {path_display}")
                    st.info(f"**Path Length:** {length} hops | **Nodes visited:** {len(path)}")

                    path_df = pd.DataFrame(
                        {"Step": range(1, len(path) + 1), "Node": path}
                    )
                    st.dataframe(path_df, use_container_width=True, hide_index=True)
                else:
                    st.warning("No path found between the selected nodes.")

    st.markdown("---")
    with st.expander("📄 View Dataset"):
        st.dataframe(df, use_container_width=True, hide_index=True)

else:
    st.info("👈 Upload a CSV file or enable the example dataset from the sidebar to get started.")

    st.markdown("### Expected CSV Format")
    example_df = pd.DataFrame(
        {"source": ["A", "A", "B", "C"], "target": ["B", "C", "D", "D"]}
    )
    st.dataframe(example_df, use_container_width=True, hide_index=True)
