from llm import embeddings
from graph import graph

from langchain_neo4j import Neo4jVector

print("Creating vector embeddings...")

Neo4jVector.from_existing_graph(
    embedding=embeddings,
    graph=graph,
    index_name="moviePlots",
    node_label="Movie",
    text_node_properties=["plot"],
    embedding_node_property="plotEmbedding",
)

print("Done!")