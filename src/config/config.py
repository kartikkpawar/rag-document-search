"""Configuration module for Agentic RAG system"""

import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_ollama import ChatOllama

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for RAG system"""
    
    
    # Model Configuration
    
    # Document Processing
    CHUNK_SIZE = 500
    CHUNK_OVERLAP = 50
    
    # Default URLs
    DEFAULT_URLS = [
        "https://lilianweng.github.io/posts/2023-06-23-agent/",
        "https://lilianweng.github.io/posts/2024-04-12-diffusion-video/"
    ]
    
    @classmethod
    def get_llm(cls):
        """Initialize and return the LLM model"""
        return ChatOllama(
                model="gemma4:12b",
                base_url="http://localhost:11434",
                temperature=0,
                reasoning=False,
              )