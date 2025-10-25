# Advanced Research AI Agent

## Overview

This project is a **advanced research AI agent** that automatically retrieves and analyzes information from **Google**, **Bing**, and **Reddit**, then synthesizes it into a detailed and context-rich answer.  
It combines **automated web retrieval**, **community insights**, and **LLM-based reasoning** to help users perform deep research from multiple perspectives in a single workflow.

It uses **LangGraph** to define a message flow between stages and **Ollama** to run a local large language model for processing and synthesis.

***

## How It Works

1. The system takes a user question as input.  
2. It runs parallel searches on Google, Bing, and Reddit (using Bright Data APIs).  
3. Reddit discussions are filtered to select relevant threads.  
4. Individual analyses are generated for each source through structured LLM prompts.  
5. Results are merged into a final synthesized answer combining all the perspectives.

***

## Setup Instructions

This is a **UV-based project**, so dependency management is minimal and setup is fast.

### 1. Clone the Repository

```
git clone https://github.com/ankushhKapoor/Advanced-Research-AI-Agent.git
cd Advanced-Research-AI-Agent
```

### 2. Sync the Environment

If you already have **uv** installed:
```
uv sync
```

If you don’t have it, install it first:
```
pip install uv
```
Then:
```
uv sync
```

This will automatically create a virtual environment and install all dependencies.

***

## Configure Ollama

The LLM used in this project is managed locally using **Ollama**.  
By default, the model used is **llama3.1:8b**. To install and serve it, run:

```
ollama pull llama3.1:8b
ollama serve
```

You can change the model in `main.py` inside this line:

```python
llm = ChatOllama(model="llama3.1:8b")
```

Replace it with any other Ollama model you prefer, for example:

```python
llm = ChatOllama(model="mistral")
```

Then pull the new model:
```
ollama pull mistral
```

***

## Running the Project

After syncing dependencies and starting the Ollama server, run:

```
python main.py
```

This will launch the interactive assistant:
```
Advanced Research AI Agent
Type 'exit' to quit
Ask me anything:
```

You can now enter any query, and the system will collect data from all sources, analyze them, and print a synthesized explanation.

***

## Environment Variables

The Bright Data API is required for online search capabilities.  
Inside your .env file, fill in your Bright Data API key like this:

```
BRIGHTDATA_API_KEY = your_brightdata_api_key_here
```
Replace your_brightdata_api_key_here with the API key generated from your Bright Data account settings.