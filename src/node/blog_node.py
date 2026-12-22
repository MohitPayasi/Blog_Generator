from src.state.state import BlogState


class BlogNode:
    """A class to represent Blog Node."""

    def __init__(self, llm):
        self.llm = llm

    def title_creation(self, state: BlogState):
        """Create the title for the Blog."""
        if state.get('topic'):
            prompt = """
            You are an expert blog content writer. Use markdown formatting.
            Generate a blog title for the {topic}. This title should be creative
            and SEO friendly."""
            system_message = prompt.format(topic=state['topic'])
            response = self.llm.invoke(system_message)
            return {'blog': {'title': response.content.strip()}}
        return {}

    def content_generation(self, state: BlogState):
        """Create the content for the Blog."""
        if state.get('topic'):
            system_prompt = """You are an expert blog writer. Use markdown
            formatting. Generate detailed blog content for the {topic}."""
            system_message = system_prompt.format(topic=state['topic'])
            response = self.llm.invoke(system_message)
            title = state.get('blog', {}).get('title', '')
            return {'blog': {'title': title, 'content': response.content}}
        return {}
             







    