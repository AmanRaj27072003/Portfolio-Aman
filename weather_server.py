#!/usr/bin/env python3
"""
==============================================================================
WEATHER MCP SERVER
==============================================================================

WHAT THIS FILE DOES:
- Provides weather data via MCP protocol
- Implements JSON-RPC 2.0 standard
- Fetches weather from wttr.in API
- Responds to tools/list, tools/call, and initialize requests

HOW IT WORKS:
1. Server runs in stdio mode (reads stdin, writes stdout)
2. Client sends JSON-RPC requests
3. Server processes and returns JSON-RPC responses
4. Communication happens via standard input/output pipes

==============================================================================
"""

import json      # For JSON-RPC message parsing
import sys       # For stdin/stdout communication
import requests  # For HTTP calls to weather API

# ==============================================================================
# WEATHER API FUNCTION
# ==============================================================================

def get_weather(city):
    """
    Fetch current weather for a city from wttr.in API

    WHY THIS FUNCTION:
    This is the CORE functionality - getting weather data.
    Everything else is just wrapping this with MCP protocol.

    HOW IT WORKS:
    1. Builds URL with city name
    2. Makes HTTP GET request to wttr.in
    3. Returns parsed weather data

    ARGS:
        city (str): City name (e.g., "Delhi", "Mumbai")

    RETURNS:
        dict: Weather data with status
            Success: {"city": "Delhi", "weather": "Clear +27°C", "status": "ok"}
            Error:   {"city": "Delhi", "error": "...", "status": "error"}

    WHY wttr.in:
    - Free weather API (no API key needed)
    - Simple text format (easy to parse)
    - Reliable and fast
    - Global coverage

    FORMAT PARAMETERS:
    %C = Weather condition (Clear, Cloudy, Rain, etc.)
    %t = Temperature with unit (+27°C)
    %w = Wind speed and direction (↘10km/h)
    """
    try:
        # Build API URL
        # Example: https://wttr.in/Delhi?format=%C+%t+%w
        url = f"https://wttr.in/{city}?format=%C+%t+%w"

        # Make HTTP GET request
        # timeout=10 means wait max 10 seconds for response
        response = requests.get(url, timeout=10)

        # Get response text and remove leading/trailing whitespace
        # Example response: "Clear +27°C ↘10km/h"
        text = response.text.strip()

        # Return success result
        return {
            "city": city.title(),      # Capitalize city name
            "weather": text,            # Raw weather string
            "status": "ok"              # Success indicator
        }

    except Exception as e:
        # If anything goes wrong (network error, timeout, etc.)
        # Return error result instead of crashing
        return {
            "city": city.title(),
            "error": str(e),           # Error message
            "status": "error"          # Error indicator
        }

# ==============================================================================
# MCP REQUEST HANDLER
# ==============================================================================

def handle_request(request):
    """
    Handle incoming MCP (JSON-RPC 2.0) requests

    WHY THIS FUNCTION:
    This is the MCP protocol router. It receives JSON-RPC requests
    and dispatches them to the appropriate handler based on method name.

    MCP PROTOCOL METHODS:
    1. tools/list     - Client asks: "What tools do you have?"
    2. tools/call     - Client asks: "Execute this tool"
    3. initialize     - Client asks: "What's your protocol version?"

    ARGS:
        request (dict): JSON-RPC 2.0 request
            {
                "jsonrpc": "2.0",
                "method": "tools/list",  # or "tools/call" or "initialize"
                "params": {...},          # Optional parameters
                "id": 1                   # Request ID for matching responses
            }

    RETURNS:
        dict: JSON-RPC 2.0 response
            Success: {"jsonrpc": "2.0", "id": 1, "result": {...}}
            Error:   {"jsonrpc": "2.0", "id": 1, "error": {...}}

    JSON-RPC 2.0 STANDARD:
    - Every request has an "id" to match request/response
    - Success responses have "result" field
    - Error responses have "error" field with code and message
    - "jsonrpc": "2.0" must be in every message
    """

    # Extract method name and request ID from request
    method = request.get("method")        # e.g., "tools/list"
    request_id = request.get("id")        # e.g., 1

    # =========================================================================
    # METHOD 1: tools/list
    # =========================================================================
    # Client wants to know what tools are available
    # This is called when client first connects to discover capabilities

    if method == "tools/list":
        """
        RESPONSE STRUCTURE:
        {
            "jsonrpc": "2.0",
            "id": <request_id>,
            "result": {
                "tools": [
                    {
                        "name": "get_weather",
                        "description": "What this tool does",
                        "inputSchema": {
                            "type": "object",
                            "properties": {...},
                            "required": [...]
                        }
                    }
                ]
            }
        }

        WHY THIS FORMAT:
        - Follows MCP specification
        - inputSchema uses JSON Schema (standard format)
        - Client uses this to know how to call tools
        - LLMs use description to decide when to use tools
        """
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {
                "tools": [{
                    # Tool identifier (must match function name)
                    "name": "get_weather",

                    # Human-readable description
                    # LLMs read this to decide when to use the tool
                    "description": "Get current weather for a city",

                    # JSON Schema defining tool parameters
                    # This tells clients what parameters are needed
                    "inputSchema": {
                        "type": "object",                    # Parameters are structured
                        "properties": {
                            "city": {
                                "type": "string",            # city is a string
                                "description": "City name"   # What city represents
                            }
                        },
                        "required": ["city"]                 # city is mandatory
                    }
                }]
            }
        }

    # =========================================================================
    # METHOD 2: tools/call
    # =========================================================================
    # Client wants to execute a specific tool with given parameters

    if method == "tools/call":
        """
        REQUEST STRUCTURE:
        {
            "jsonrpc": "2.0",
            "method": "tools/call",
            "params": {
                "name": "get_weather",              # Which tool to call
                "arguments": {"city": "Delhi"}      # Tool parameters
            },
            "id": 2
        }

        RESPONSE STRUCTURE:
        {
            "jsonrpc": "2.0",
            "id": 2,
            "result": {
                "content": [
                    {
                        "type": "text",
                        "text": "JSON string with result"
                    }
                ]
            }
        }

        WHY CONTENT ARRAY:
        - MCP supports multiple content types (text, images, etc.)
        - We only use text, but format must be array
        - Future-proof for other content types
        """

        # Extract tool name and arguments from request
        tool_name = request["params"]["name"]              # e.g., "get_weather"
        city = request["params"]["arguments"]["city"]      # e.g., "Delhi"

        # Only handle get_weather tool (could expand to more tools)
        if tool_name == "get_weather":
            # Execute the weather function
            result = get_weather(city)

            # Return result in MCP format
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    # Content must be array (MCP standard)
                    "content": [{
                        "type": "text",                    # Content type
                        "text": json.dumps(result)         # JSON-encoded result
                    }]
                }
            }

    # =========================================================================
    # METHOD 3: initialize
    # =========================================================================
    # Client wants to know server capabilities and protocol version
    # This is called first when client connects

    if method == "initialize":
        """
        RESPONSE STRUCTURE:
        {
            "jsonrpc": "2.0",
            "id": 1,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {
                    "name": "weather-server",
                    "version": "1.0.0"
                }
            }
        }

        WHY THIS:
        - protocolVersion: MCP version we support
        - capabilities: What features we support (tools in this case)
        - serverInfo: Server identification
        """
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {
                # MCP protocol version we implement
                "protocolVersion": "2024-11-05",

                # What capabilities we support
                # "tools": {} means we support tools
                "capabilities": {"tools": {}},

                # Server identification
                "serverInfo": {
                    "name": "weather-server",
                    "version": "1.0.0"
                }
            }
        }

    # =========================================================================
    # UNKNOWN METHOD
    # =========================================================================
    # If method is not recognized, return error

    """
    ERROR RESPONSE:
    {
        "jsonrpc": "2.0",
        "id": <request_id>,
        "error": {
            "code": -32601,                    # Standard JSON-RPC error code
            "message": "Method not found: ..." # Human-readable error
        }
    }

    JSON-RPC ERROR CODES:
    -32700: Parse error (invalid JSON)
    -32600: Invalid request
    -32601: Method not found
    -32602: Invalid params
    -32603: Internal error
    """
    return {
        "jsonrpc": "2.0",
        "id": request_id,
        "error": {
            "code": -32601,                          # Method not found
            "message": f"Unknown method: {method}"   # Error description
        }
    }

# ==============================================================================
# SERVER MAIN LOOP
# ==============================================================================

def run():
    """
    Run the MCP server in stdio mode

    WHY STDIO MODE:
    - MCP servers communicate via stdin/stdout
    - Client spawns server as subprocess
    - Client writes to server's stdin
    - Server writes to client's stdout
    - Simple, standard inter-process communication

    HOW IT WORKS:
    1. Read line from stdin (JSON-RPC request)
    2. Parse JSON
    3. Handle request
    4. Write response to stdout (JSON-RPC response)
    5. Repeat forever (until stdin closes)

    WHY FLUSH:
    - flush=True ensures output is sent immediately
    - Without flush, output might be buffered
    - Buffering would delay responses to client

    ERROR HANDLING:
    - Try/except on each line (not whole loop)
    - Server keeps running even if one request fails
    - Silent failures (no error output to avoid breaking protocol)
    """

    # Infinite loop - server runs until stdin closes
    for line in sys.stdin:
        try:
            # Parse incoming JSON-RPC request
            # strip() removes whitespace and newlines
            request = json.loads(line.strip())

            # Handle the request (dispatch to appropriate method)
            response = handle_request(request)

            # Send JSON-RPC response to stdout
            # flush=True sends immediately (no buffering)
            print(json.dumps(response), flush=True)

        except:
            # If anything goes wrong, silently continue
            # Why silent: stdout is for protocol messages only
            # Errors would break the JSON-RPC communication
            pass

# ==============================================================================
# ENTRY POINT
# ==============================================================================

if __name__ == "__main__":
    """
    Script entry point - supports two modes:

    MODE 1: Test Mode
        Command: python3 weather_server_minimal.py test
        Purpose: Test the weather API directly (no MCP protocol)
        Use: Quick verification that weather API works

    MODE 2: Server Mode (default)
        Command: python3 weather_server_minimal.py
        Purpose: Run as MCP server (stdio mode)
        Use: Called by MCP clients

    WHY TWO MODES:
    - Test mode: Easy to verify weather API works
    - Server mode: Normal MCP operation
    """

    if len(sys.argv) > 1 and sys.argv[1] == "test":
        # =====================================================================
        # TEST MODE
        # =====================================================================
        # Directly test weather API without MCP protocol

        print("Testing Weather API...")

        # Test with 3 cities
        for city in ["Delhi", "Mumbai", "Bengaluru"]:
            result = get_weather(city)

            # Print result
            # If successful: "Delhi: Clear +27°C ↘10km/h"
            # If error:      "Delhi: Error - <error message>"
            if result.get("status") == "ok":
                print(f"{result['city']}: {result['weather']}")
            else:
                print(f"{result['city']}: Error - {result['error']}")

    else:
        # =====================================================================
        # SERVER MODE
        # =====================================================================
        # Run as MCP server (stdio mode)
        # This is the normal operation mode when called by clients

        run()
