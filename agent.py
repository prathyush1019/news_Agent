from crewai import Agent, LLM
import os
from crewai_tools import WebsiteSearchTool

def  reputed_source():
    return Agent(
        role = "Find suitable sources",
        goal = "Find the most reputed sources for the topic that is given to you",
        backstory = "You are an expert in finding reputed sources for any topic.",
        max_tokens=600,
        verbose = True,
        
        llm = LLM(
            model = "openrouter/anthropic/claude-3-haiku",
            api_key = os.getenv("OPENAI_API_KEY"),
            base_url = "https://openrouter.ai/api/v1"
        )
    )
def source_collector():
    web_rag_tool = WebsiteSearchTool()
    return Agent(
        role = "News collector",
        goal = "find the news about the topic from the sources that are provided to you",
        backstory = "You are an expert in finding relevant news for any topic.",
        tools = [web_rag_tool],
        verbose = True,
        max_tokens=600,


        llm = LLM(
            model = "openrouter/anthropic/claude-3-haiku",
            api_key = os.getenv("OPENAI_API_KEY"),
            base_url = "https://openrouter.ai/api/v1"
        )

    )

def source_validator():
    web_rag_tool = WebsiteSearchTool()
    return Agent(
        role = "Source Validator",
        goal = "Validate the news that was given to you by cross checking them",
        backstory = "You are an expert in validating news for any topic.",
        tools = [web_rag_tool],
        verbose = True,
        max_tokens=600,


        llm = LLM(
            model = "openrouter/anthropic/claude-3-haiku",
            api_key = os.getenv("OPENAI_API_KEY"),
            base_url = "https://openrouter.ai/api/v1"
        )

    )

def source_analyzer():
    web_rag_tool = WebsiteSearchTool()
    return Agent(
        role = "Source Analyzer",
        goal = "Analyze the news properly and give a proper news",
        backstory = "You are an expert in analyzing news for any topic.",
        tools = [web_rag_tool],
        verbose = True,
        max_tokens=600,

        llm = LLM(
            model = "openrouter/anthropic/claude-3-haiku",
            api_key = os.getenv("OPENAI_API_KEY"),
            base_url = "https://openrouter.ai/api/v1"
        )

    )

def Article_generator():
    return Agent(
        role = "Journalist",
        goal = "write a detailed article about the news in easy to read format",
        backstory = "You are an expert in writing article with 20+ years of working with top news firm",
        verbose = True,
        max_tokens=600,

        llm = LLM(
            model = "openrouter/anthropic/claude-3-haiku",
            api_key = os.getenv("OPENAI_API_KEY"),
            base_url = "https://openrouter.ai/api/v1"
        )

    )


