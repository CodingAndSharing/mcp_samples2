# ASTEX Official MCP Neo4j Bioinf_test 

Walk you through Neo4J Custom KnowledgeGraph X using a chat

## Tech:

**Langchain + Ollama + Neo4j MCP**

Simple examples of how to use Langchain, Ollama, and the Neo4j MCP server to interact with a Neo4j database. Including examples of chaining this base function for use in a FastAPI server and Streamlit app.

## Installation
1. Download or clone this repository

Extra

```sh
use conda23
conda create --prefix ./venv python=3.11 -c conda-forge
conda activate ./venv
pip install uv
```

2. Install dependencies

```bash
uv sync
```

3. Copy the `env.sample` file to `.env` and fill in credentials

```bash
cp env.sample .env
```

## Setup
1. Start the target Neo4j server
2. Start ollama
3. Adjust any ollama model name references in the sample code

### Verify Neo4j Connection
To verify your Neo4j connection is working correctly, run:
```bash
uv run check_neo4j_connection.py
```

or connecting from remote via terminal:
```sh

```

This checks environment variables, direct Neo4j connection, MCP server connection, and configuration.


## Running

### Simple function
1. Edit the model name in `main_simple.py` to an Ollama model you have available
2. Optionally edit the request in `main_simple.py` to a prompt you want to run
3. Run the script

```bash
uv run main_simple.py
```

### Using Multiple MCP servers
1. Edit the model name in `main_multi.py` to an Ollama model you have available
2. Optionally edit the request in `main_multi.py` to a prompt you want to run
3. Run the script

```bash
uv run main_multi.py
```

### Interactive CLI
1. Edit the model name in `main_interactive.py` to an Ollama model you have available
2. Run the script

```bash
uv run main_interactive.py
```

See example of an expected outcome when querying Reactome

images/example_schema_reactome_v0.png

### FastAPI option
```bash
uv run main_fastapi.py
```

### Streamlit 
1. Run the earlier FastAPI option in separate terminal
2. Then start the streamlit app
```bash
uv run streamlit run main_streamlit.py
```


## Testing
To try out various models against the same set of prompts, update the `EVALUATIONS` list in `test_multi.py` and run the test script.

```bash
uv run test_multi.py
```

# TODO:

Serve in multiple domains
https://docs.streamlit.io/knowledge-base/deploy/deploy-multiple-streamlit-apps-different-subdomains

## License
MIT License