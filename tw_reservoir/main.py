import asyncio
import os
import sys
from dotenv import load_dotenv

# Ensure we can import from src
# Add the project root to sys.path so we can import 'tw_reservoir'
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from google.adk.runners import Runner
from google.adk.services import InMemorySessionService
from tw_reservoir.agent import create_agent

async def main():
    load_dotenv()
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY not found in environment variables.")
        print("Please set it in .env or export it.")
        # Don't return, let it fail naturally if runner handles it, or just warn.
        # But usually we need it.
    
    # Initialize Agent
    print("Initializing Taiwan Reservoir Agent...")
    try:
        agent = create_agent(model_name="gemini-2.5-flash")
    except Exception as e:
        print(f"Failed to create agent: {e}")
        return

    # Initialize Service and Runner
    session_service = InMemorySessionService()
    runner = Runner(agent=agent, session_service=session_service)
    
    session_id = "reservoir_session_001"
    
    print("\n🇹🇼 台灣水庫小幫手 (Taiwan Reservoir Bot) 已啟動！ (按 Ctrl+C 退出/Exit)")
    print("你可以問：'全台水庫狀況如何？' 或 '石門水庫還有水嗎？' 或 '哪些水庫缺水？'")
    
    while True:
        try:
            user_input = input("\nUser > ")
            if not user_input.strip():
                continue
                
            if user_input.lower() in ["exit", "quit"]:
                print("Bye!")
                break
            
            # Run the agent
            result = await runner.run(session_id=session_id, input=user_input)
            
            # Print response
            # Assuming result has .output.text based on adk-tw-forex example
            if hasattr(result, 'output') and hasattr(result.output, 'text'):
                print(f"Agent > {result.output.text}")
            else:
                print(f"Agent > {result}")
            
        except KeyboardInterrupt:
            print("\nBye!")
            break
        except Exception as e:
            print(f"\nError: {e}")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
