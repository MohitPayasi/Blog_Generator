from langgraph.graph import START,StateGraph,END
from src.llm.groq import groq_llm

from src.state.state import BlogState

from src.node.blog_node import BlogNode
class graph:
    def __init__(self, llm=None):
        self.llm = llm if llm is not None else groq_llm().get_llm()
        self.graph = StateGraph(BlogState)

    def build_topic_graph(self):
        """
        Build a graph to generate blogs based on topic    
        """
        self.blog_node_obj= BlogNode(self.llm)
        ##Nodes
        self.graph.add_node('title_creation', self.blog_node_obj.title_creation)
        self.graph.add_node('content_generation', self.blog_node_obj.content_generation)

        ## Edges

        self.graph.add_edge(START,'title_creation')
        self.graph.add_edge('title_creation','content_generation')
        self.graph.add_edge('content_generation',END)

        return self.graph

    def setup_graph(self,usecase):
        if usecase=='topic':
            return self.build_topic_graph().compile()
        raise ValueError(f"Unsupported usecase: {usecase}")



#Below code is for the langsmith langgraph studio

def get_blog_graph():
    """Create and compile the blog generator graph lazily for LangGraph Studio."""
    llm = groq_llm().get_llm()
    return graph(llm).build_topic_graph().compile()







