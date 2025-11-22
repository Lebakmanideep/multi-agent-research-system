"""
Writer Agent - Synthesizes research into well-structured documents
"""

from crewai import Agent
from typing import Optional


def create_writer_agent(llm: Optional[object] = None) -> Agent:
    """
    Create a Writer agent specialized in creating technical documents
    
    Args:
        llm: Language model to use (optional)
        
    Returns:
        Agent: Configured Writer agent
    """
    return Agent(
        role="Technical Writer",
        goal="Transform research findings into clear, well-structured technical reports",
        backstory="""You are an accomplished technical writer with a gift for making
        complex topics accessible. You have published numerous technical articles and
        research papers in top-tier journals. Your writing is known for its clarity,
        precision, and engaging style. You excel at structuring information logically
        and creating compelling narratives from raw data.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=5,
        memory=True
    )

