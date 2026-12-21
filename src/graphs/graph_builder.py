from langgraph.graph import START,StateGraph,END
from src.llm.groq import groq_llm

from src.state.state import BlogState

class graph:
    def __init__(self,llm):
        self.llm=llm
        self.graph= StateGraph(BlogState)

    def build_topic_graph(self):
        """
        Build a graph to generate blogs based on topic    
        """
        ##Nodes
        self.graph.add_node('title_creation','')
        self.graph.add_node('content_generation','')

        ## Edges

        self.graph.add_edge(START,'title_creation')
        self.graph.add_edge('title_creation','content_generation')
        self.graph.add_edge('content_generation',END)

        return self.graph






      
