#!/usr/bin/env python3
"""
Check Neo4j connection for main_multi.py
Tests both direct Neo4j connection and MCP server connection
"""
import asyncio
import os
import sys
from neo4j import GraphDatabase
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def check_env_variables():
    """Check if required environment variables are set"""
    print("=" * 60)
    print("1. Checking Environment Variables")
    print("=" * 60)
    
    required_vars = ['NEO4J_URI', 'NEO4J_USERNAME', 'NEO4J_PASSWORD']
    all_present = True
    
    for var in required_vars:
        value = os.getenv(var)
        if value:
            if var == 'NEO4J_PASSWORD':
                print(f"✓ {var}: {'*' * len(value)} (set)")
            else:
                print(f"✓ {var}: {value}")
        else:
            print(f"✗ {var}: NOT SET")
            all_present = False
    
    print()
    return all_present

def check_direct_neo4j_connection():
    """Test direct connection to Neo4j"""
    print("=" * 60)
    print("2. Testing Direct Neo4j Connection")
    print("=" * 60)
    
    uri = os.getenv('NEO4J_URI')
    username = os.getenv('NEO4J_USERNAME')
    password = os.getenv('NEO4J_PASSWORD')
    database = os.getenv('NEO4J_DATABASE', 'neo4j')
    
    try:
        driver = GraphDatabase.driver(uri, auth=(username, password))
        with driver.session(database=database) as session:
            result = session.run("RETURN 1 as test")
            record = result.single()
            if record and record["test"] == 1:
                print(f"✓ Successfully connected to Neo4j at {uri}")
                
                # Get node count
                result = session.run("MATCH (n) RETURN count(n) as count")
                count = result.single()["count"]
                print(f"✓ Database has {count} nodes")
                
                driver.close()
                print()
                return True
    except Exception as e:
        print(f"✗ Failed to connect to Neo4j: {e}")
        print()
        return False

async def check_mcp_server_connection():
    """Test MCP server connection"""
    print("=" * 60)
    print("3. Testing MCP Server Connection")
    print("=" * 60)
    
    # Create environment dict
    env = dict(os.environ)
    env['NEO4J_URI'] = os.getenv('NEO4J_URI', 'bolt://localhost:7687')
    env['NEO4J_USERNAME'] = os.getenv('NEO4J_USERNAME', 'neo4j')
    env['NEO4J_PASSWORD'] = os.getenv('NEO4J_PASSWORD', '')
    env['NEO4J_DATABASE'] = os.getenv('NEO4J_DATABASE', 'neo4j')
    
    server_params = StdioServerParameters(
        command="uvx",
        args=["mcp-neo4j-cypher@0.2.4", "--transport", "stdio"],
        transport="stdio",
        env=env
    )
    
    try:
        print("Connecting to MCP Neo4j Cypher server...")
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                print("✓ Successfully connected to MCP server")
                
                # List available tools
                result = await session.list_tools()
                print(f"✓ Available tools: {len(result.tools)}")
                for tool in result.tools:
                    print(f"  - {tool.name}")
                
                print()
                return True
    except Exception as e:
        print(f"✗ Failed to connect to MCP server: {e}")
        import traceback
        traceback.print_exc()
        print()
        return False

async def check_main_multi_config():
    """Test main_multi.py configuration"""
    print("=" * 60)
    print("4. Testing main_multi.py Configuration")
    print("=" * 60)
    
    try:
        from main_multi import MCP_SERVER_CONFIGS, get_mcp_env
        
        print(f"✓ main_multi.py imported successfully")
        print(f"✓ Number of configured MCP servers: {len(MCP_SERVER_CONFIGS)}")
        
        for name, config in MCP_SERVER_CONFIGS.items():
            print(f"\n  Server: {name}")
            print(f"    Command: {config['command']}")
            print(f"    Args: {' '.join(config['args'])}")
            env = config.get('env', {})
            neo4j_uri = env.get('NEO4J_URI', 'NOT SET')
            print(f"    NEO4J_URI in config: {neo4j_uri}")
        
        print()
        return True
    except Exception as e:
        print(f"✗ Failed to load main_multi.py: {e}")
        import traceback
        traceback.print_exc()
        print()
        return False

async def main():
    """Run all checks"""
    print("\n" + "=" * 60)
    print("Neo4j Connection Check for main_multi.py")
    print("=" * 60 + "\n")
    
    results = {
        "env_vars": check_env_variables(),
        "direct_neo4j": check_direct_neo4j_connection(),
        "mcp_server": await check_mcp_server_connection(),
        "main_multi_config": await check_main_multi_config()
    }
    
    # Summary
    print("=" * 60)
    print("Summary")
    print("=" * 60)
    
    for check, status in results.items():
        symbol = "✓" if status else "✗"
        print(f"{symbol} {check.replace('_', ' ').title()}: {'PASS' if status else 'FAIL'}")
    
    all_passed = all(results.values())
    print("\n" + "=" * 60)
    if all_passed:
        print("✓ All checks passed! main_multi.py should work correctly.")
    else:
        print("✗ Some checks failed. Please review the errors above.")
        print("\nTroubleshooting:")
        if not results["env_vars"]:
            print("- Check your .env file has NEO4J_URI, NEO4J_USERNAME, NEO4J_PASSWORD")
        if not results["direct_neo4j"]:
            print("- Verify Neo4j server is running and credentials are correct")
        if not results["mcp_server"]:
            print("- Check that uvx can install and run mcp-neo4j-cypher")
        if not results["main_multi_config"]:
            print("- Check main_multi.py for syntax or import errors")
    print("=" * 60 + "\n")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
