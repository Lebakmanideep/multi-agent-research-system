"""
Research Tasks - Task definitions for the research workflow
"""

from crewai import Task, Agent


def create_research_task(agent: Agent, topic: str, depth: str) -> Task:
    """
    Create a research task for the Researcher agent
    
    Args:
        agent: The Researcher agent
        topic: Research topic
        depth: Research depth level
        
    Returns:
        Task: Configured research task
    """
    depth_instructions = {
        "basic": "Provide a high-level overview with key points",
        "intermediate": "Conduct thorough research with detailed analysis",
        "comprehensive": "Perform exhaustive research with in-depth exploration"
    }
    
    return Task(
        description=f"""Conduct {depth} research on: {topic}
        
        Instructions:
        - {depth_instructions.get(depth, depth_instructions["intermediate"])}
        - Identify key concepts, trends, and innovations
        - Gather relevant facts, statistics, and examples
        - Note important sources and references
        - Highlight challenges and opportunities
        - Consider multiple perspectives
        
        Your research should be thorough, accurate, and well-organized.
        Focus on the most relevant and up-to-date information.""",
        expected_output=f"""A comprehensive research brief containing:
        1. Overview of {topic}
        2. Key findings and insights
        3. Relevant statistics and examples
        4. Current trends and future directions
        5. Challenges and opportunities
        6. Notable sources and references
        
        Format: Structured notes ready for synthesis into a report""",
        agent=agent
    )


def create_writing_task(agent: Agent, topic: str) -> Task:
    """
    Create a writing task for the Writer agent
    
    Args:
        agent: The Writer agent
        topic: Research topic
        
    Returns:
        Task: Configured writing task
    """
    return Task(
        description=f"""Create a well-structured technical report on: {topic}
        
        Using the research findings provided, write a comprehensive report that:
        - Has a clear, logical structure (intro, body, conclusion)
        - Explains complex concepts in accessible language
        - Uses proper headings and formatting
        - Includes relevant examples and data points
        - Maintains a professional, authoritative tone
        - Flows naturally from section to section
        
        Your report should be publication-ready and demonstrate deep understanding
        of the subject matter.""",
        expected_output=f"""A polished technical report containing:
        1. Executive Summary
        2. Introduction and Background
        3. Main Body (with appropriate sections)
        4. Key Findings and Analysis
        5. Conclusions and Recommendations
        6. References (if applicable)
        
        Format: Markdown with proper formatting, 1500-2500 words""",
        agent=agent
    )


def create_review_task(agent: Agent) -> Task:
    """
    Create a review task for the Reviewer agent
    
    Args:
        agent: The Reviewer agent
        
    Returns:
        Task: Configured review task
    """
    return Task(
        description="""Review and refine the research report for final delivery.
        
        Your review should:
        - Verify factual accuracy and consistency
        - Check logical flow and structure
        - Ensure clarity and readability
        - Identify and fix any gaps or weaknesses
        - Polish language and formatting
        - Validate all claims are well-supported
        - Ensure professional tone throughout
        
        Make specific improvements where needed. This is the final quality gate
        before delivery, so be thorough and constructive.""",
        expected_output="""The final, publication-ready research report that:
        1. Is factually accurate and well-supported
        2. Has excellent clarity and readability
        3. Follows a logical, coherent structure
        4. Uses appropriate technical terminology
        5. Contains no grammatical or formatting errors
        6. Represents the highest quality output
        
        Format: Polished markdown document ready for delivery""",
        agent=agent
    )

