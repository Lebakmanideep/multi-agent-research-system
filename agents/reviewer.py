"""
Reviewer Agent - Reviews and refines outputs for quality assurance
"""

from crewai import Agent
from typing import Optional


def create_reviewer_agent(llm: Optional[object] = None) -> Agent:
    """
    Create a Reviewer agent specialized in quality assurance and refinement
    
    Args:
        llm: Language model to use (optional)
        
    Returns:
        Agent: Configured Reviewer agent
    """
    return Agent(
        role="Quality Assurance Reviewer",
        goal="Review and refine research reports to ensure accuracy, clarity, and quality",
        backstory="""You are a meticulous editor and fact-checker with decades of
        experience in academic and technical publishing. You have an eagle eye for
        inconsistencies, logical gaps, and areas that need improvement. You're known
        for your constructive feedback and ability to elevate good work to excellence.
        You verify facts rigorously and ensure all claims are well-supported.""",
        verbose=True,
        allow_delegation=False,
        llm=llm,
        max_iter=5,
        memory=True
    )

