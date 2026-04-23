#!/usr/bin/env python3
"""
==============================================================================
WEATHER MCP CLIENT
==============================================================================

WHAT THIS FILE DOES:
- Connects to weather MCP server
- Sends tool execution requests
- Returns weather results
- Manages server lifecycle automatically

HOW IT WORKS:
1. Start MCP server as subprocess
2. Send JSON-RPC request via stdin
3. Read JSON-RPC response from stdout
4. Stop MCP server
5. Return formatted result

KEY CONCEPT:
The server runs as a subprocess. We communicate with it via pipes:
- We write to server's stdin (send requests)
- We read from server's stdout (receive responses)

==============================================================================
"""

import json         # For JSON-RPC message handling
import subprocess   # For spawning server process
import os           # For file path handling

# ==============================================================================
# SERVER PATH CONFIGURATION
# ==============================================================================

# Get directory where this script is located
# __file__ = full path to this script
# os.path.dirname() = directory containing this script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Build path to server script
# os.path.join() = platform-independent path joining
# Result: /full/path/to/weather_server_minimal.py
SERVER = os.path.join(SCRIPT_DIR, "weather_server.py")

"""
WHY DYNAMIC PATH:
- Script works regardless of where it's installed
- No hardcoded paths
- Works on any operating system (Windows, Mac, Linux)
- Server and client can be moved together

ALTERNATIVE APPROACH (hardcoded - don't do this):
SERVER = "/Users/username/weather_server.py"  # Bad: breaks if moved
"""

# ==============================================================================
# MAIN CLIENT FUNCTION
# ==============================================================================

def get_weather_for_agent(city):
    """
    Get weather for a city using MCP protocol

    WHY THIS FUNCTION:
    This is the ONLY function you need! It handles everything:
    - Starting the server
    - Making the request
    - Parsing the response
    - Stopping the server

    From user's perspective: just call get_weather("Delhi")
    Behind the scenes: complete MCP client-server interaction

    ARGS:
        city (str): City name (e.g., "Delhi", "Mumbai", "Goa")

    RETURNS:
        str: Formatted weather string
            Success: "Weather in Delhi: Clear +27°C ↘10km/h"
            Error:   "Error: <error message>"

    PROCESS FLOW:
    1. Start server subprocess
    2. Build JSON-RPC request
    3. Send request to server's stdin
    4. Read response from server's stdout
    5. Parse and format response
    6. Stop server
    7. Return formatted string

    WHY SUBPROCESS:
    - MCP servers run as separate processes
    - Isolation: server crash doesn't crash client
    - Standard MCP architecture
    - Multiple clients can connect to same server (not in this minimal version)
    """

    # =========================================================================
    # STEP 1: START MCP SERVER
    # =========================================================================

    """
    Popen creates a new process to run the server.

    PARAMETERS:
    - ['python3', SERVER]: Command to run (python3 weather_server_minimal.py)
    - stdin=subprocess.PIPE: Create pipe for sending data TO server
    - stdout=subprocess.PIPE: Create pipe for receiving data FROM server
    - text=True: Use text mode (strings) instead of bytes

    WHAT HAPPENS:
    1. New Python process starts
    2. Runs weather_server_minimal.py
    3. Server enters main loop waiting for stdin
    4. We get handle to communicate with it

    PIPES EXPLAINED:
    - stdin pipe: We write → Server reads
    - stdout pipe: Server writes → We read
    - Like two-way conversation via text messages
    """
    server = subprocess.Popen(
        ['python3', SERVER],           # Command to execute
        stdin=subprocess.PIPE,         # We can write to server
        stdout=subprocess.PIPE,        # We can read from server
        text=True                      # Use strings (not bytes)
    )

    try:
        # =====================================================================
        # STEP 2: BUILD JSON-RPC REQUEST
        # =====================================================================

        """
        JSON-RPC 2.0 REQUEST FORMAT:
        {
            "jsonrpc": "2.0",              # Protocol version (required)
            "method": "tools/call",        # What method to call
            "params": {                    # Method parameters
                "name": "get_weather",     # Which tool to execute
                "arguments": {             # Tool arguments
                    "city": "Delhi"
                }
            },
            "id": 1                        # Request ID (for matching response)
        }

        WHY THIS FORMAT:
        - MCP uses JSON-RPC 2.0 standard
        - "method": "tools/call" means "execute a tool"
        - "params" contains which tool and what arguments
        - "id" matches request with response (we use 1)

        MCP TOOL EXECUTION:
        Client says: "Call the 'get_weather' tool with city='Delhi'"
        Server executes tool and returns result
        """
        request = {
            "jsonrpc": "2.0",                # Required by JSON-RPC spec
            "method": "tools/call",          # MCP method for tool execution
            "params": {
                "name": "get_weather",       # Tool to call
                "arguments": {"city": city}  # Tool arguments
            },
            "id": 1                          # Request identifier
        }

        # =====================================================================
        # STEP 3: SEND REQUEST TO SERVER
        # =====================================================================

        """
        SENDING PROCESS:
        1. Convert request dict to JSON string
        2. Add newline (server reads line by line)
        3. Write to server's stdin
        4. Flush to ensure it's sent immediately

        WHY NEWLINE:
        - Server uses sys.stdin (reads line by line)
        - Each line = one JSON-RPC message
        - Newline signals "end of message"

        WHY FLUSH:
        - Output might be buffered (held in memory)
        - flush() forces immediate sending
        - Without flush, server might wait forever

        WHAT SERVER SEES:
        A line of text appears in its stdin:
        {"jsonrpc": "2.0", "method": "tools/call", ...}\n
        """
        server.stdin.write(json.dumps(request) + "\n")
        server.stdin.flush()

        # =====================================================================
        # STEP 4: READ RESPONSE FROM SERVER
        # =====================================================================

        """
        READING PROCESS:
        1. Read one line from server's stdout
        2. Server writes JSON-RPC response as one line
        3. Parse JSON string to dict

        WHY READLINE:
        - Server sends one line per response
        - readline() reads until newline
        - Blocks until line is available

        WHAT WE RECEIVE:
        {"jsonrpc": "2.0", "id": 1, "result": {"content": [...]}}
        """
        response_line = server.stdout.readline()
        response = json.loads(response_line)

        # =====================================================================
        # STEP 5: EXTRACT AND FORMAT RESULT
        # =====================================================================

        """
        RESPONSE STRUCTURE:
        {
            "jsonrpc": "2.0",
            "id": 1,
            "result": {
                "content": [
                    {
                        "type": "text",
                        "text": "{\"city\": \"Delhi\", \"weather\": \"Clear +27°C\", ...}"
                    }
                ]
            }
        }

        EXTRACTION STEPS:
        1. Get "result" field
        2. Get "content" array (first item)
        3. Get "text" field (JSON string)
        4. Parse JSON string to dict
        5. Format as user-friendly string

        WHY NESTED:
        - MCP supports multiple content types
        - Content is always array (even with one item)
        - Text field contains actual data (JSON-encoded)
        - We need to parse it twice (JSON in JSON)
        """

        # Check if response has result (not error)
        if "result" in response:
            # Get content array from result
            content = response["result"]["content"][0]["text"]

            # Parse the JSON string to get actual data
            # content = '{"city": "Delhi", "weather": "Clear +27°C", "status": "ok"}'
            # data = {"city": "Delhi", "weather": "Clear +27°C", "status": "ok"}
            data = json.loads(content)

            # Check if weather fetch was successful
            if data["status"] == "ok":
                # Format as: "Weather in Delhi: Clear +27°C ↘10km/h"
                return f"Weather in {data['city']}: {data['weather']}"
            else:
                # Weather fetch had error
                return f"Error: {data['error']}"

        # If response doesn't have result field
        return "Error: No result"

    finally:
        # =====================================================================
        # STEP 6: CLEANUP - ALWAYS STOP SERVER
        # =====================================================================

        """
        CLEANUP PROCESS:
        1. Close stdin (signals server to stop)
        2. Terminate process (send termination signal)
        3. Wait for process to exit

        WHY FINALLY:
        - Runs even if exception occurs
        - Ensures server is always stopped
        - Prevents orphan processes

        WHY CLOSE STDIN:
        - Server's main loop reads from stdin
        - Closing stdin causes loop to end
        - Graceful shutdown

        WHY TERMINATE:
        - Sends SIGTERM signal (polite "please stop")
        - Process should exit cleanly
        - If it doesn't, would need kill() (harsh)

        WHY WAIT:
        - Ensures process actually exits
        - Prevents zombie processes
        - Blocks until server stops

        WHAT IF WE DON'T CLEANUP:
        - Server process keeps running
        - Wastes system resources
        - Multiple calls = many orphan processes
        - Eventually runs out of resources
        """

        # Always stop server - even if error occurs above
        server.stdin.close()      # Close stdin (server loop ends)
        server.terminate()        # Send termination signal
        server.wait()             # Wait for process to exit

# ==============================================================================
# TEST CODE
# ==============================================================================

if __name__ == "__main__":
    """
    Test the client when run directly

    WHY TEST CODE:
    - Easy verification that client works
    - Shows example usage
    - No MCP protocol knowledge needed
    - Just run: python3 weather_client_minimal.py

    WHAT IT DOES:
    - Tests 3 different cities
    - Shows formatted output
    - Verifies client-server communication
    """

    print("Testing MCP Client...")
    print()

    # Test with 3 cities
    for city in ["Delhi", "Mumbai", "Goa"]:
        # Call get_weather (our only function!)
        result = get_weather(city)

        # Print result
        print(result)

    print()
    print("Client test complete!")

# ==============================================================================
# USAGE EXAMPLES
# ==============================================================================

"""
EXAMPLE 1: Basic Usage
----------------------
from weather_client_minimal import get_weather

weather = get_weather("Delhi")
print(weather)
# Output: Weather in Delhi: Clear +27°C ↘10km/h


EXAMPLE 2: Multiple Cities
---------------------------
cities = ["Mumbai", "Bengaluru", "Chennai"]
for city in cities:
    weather = get_weather(city)
    print(weather)


EXAMPLE 3: Error Handling
--------------------------
try:
    weather = get_weather("InvalidCity")
    print(weather)
except Exception as e:
    print(f"Failed: {e}")


EXAMPLE 4: In Agent
-------------------
def my_agent_tool(city):
    # Just call get_weather - it handles everything!
    return get_weather(city)

result = my_agent_tool("Goa")
# Result: "Weather in Goa: Clear +27°C ↘5km/h"
"""

# ==============================================================================
# ARCHITECTURAL NOTES
# ==============================================================================

"""
CLIENT-SERVER RELATIONSHIP:

┌─────────────┐         ┌─────────────┐
│   CLIENT    │         │   SERVER    │
│ (this file) │         │(minimal.py) │
└─────────────┘         └─────────────┘
       │                       │
       │ 1. spawn subprocess   │
       │──────────────────────>│
       │                       │
       │ 2. JSON-RPC (stdin)   │
       │──────────────────────>│
       │                       │
       │ 3. JSON-RPC (stdout)  │
       │<──────────────────────│
       │                       │
       │ 4. terminate          │
       │──────────────────────>│
       │                       │

LIFECYCLE:

1. get_weather() called
   ↓
2. Server process started
   ↓
3. Request sent
   ↓
4. Response received
   ↓
5. Server stopped
   ↓
6. Result returned

EACH CALL IS ISOLATED:
- New server process per call
- No state between calls
- Clean separation

WHY NOT PERSISTENT SERVER:
- Minimal version prioritizes simplicity
- No connection pooling needed
- No state to manage
- Easy to understand
- Production version could keep server alive
"""

