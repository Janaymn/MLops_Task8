# autogen_multi_agent.py
import os
import autogen
from typing import Literal

# --- Configuration ---
# 1. Groq LLM configuration (Requires GROQ_API_KEY env var)
GROQ_MODEL = "llama-3.3-70b-versatile" 

config_list_groq = [
    {
        "api_type": "groq", 
        "model": GROQ_MODEL, 
        "api_key": os.environ.get("GROQ_API_KEY"),
    }
]

# Fallback check
if not config_list_groq[0].get("api_key"):
    print("FATAL: Please set the GROQ_API_KEY environment variable.")
    exit()

# --- Tool Definitions ---

def web_search_tool(topic: str) -> str:
    """
    TOOL: Simulates a web search for the Researcher Agent.
    
    Args:
        topic: The topic to search for.
    
    Returns:
        A mock JSON string containing search results.
    """
    print(f"\n[TOOL CALL: web_search_tool] Simulating search for: '{topic}'...")
    
    # Mock data relevant to a research topic
    if "quantum computing" in topic.lower():
        result = {
            "query": topic,
            "results": [
                "Google's Sycamore processor achieved Quantum Supremacy using 53 qubits.",
                "Primary challenge is maintaining coherence (keeping qubits stable).",
                "Applications are focused on drug discovery, financial modeling, and material science.",
                "Current devices are primarily NISQ (Noisy Intermediate-Scale Quantum) technology."
            ]
        }
    else:
        result = {"query": topic, "results": ["No specific results found for this topic."]}

    # Returning a structured string for the LLM to parse easily
    return str(result)

def save_final_note(note_content: str, filename: Literal["research_notepad.txt"] = "research_notepad.txt") -> str:
    """
    TOOL: Saves the final structured report to a file (mimics the Notepad function).
    
    Args:
        note_content: The final structured text from the Executor Agent.
        filename: The name of the file to save the report to.
    
    Returns:
        A confirmation message.
    """
    print(f"\n[TOOL CALL: save_final_note] Saving final summary to {filename}...")
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"--- FINAL RESEARCH NOTE: {note_content[:50].strip()}... ---\n\n")
            f.write(note_content)
        return f"Successfully saved final note to: {os.path.abspath(filename)}"
    except Exception as e:
        return f"ERROR: Could not save file. {e}"


# --- Agent Definitions ---

# 1. User Agent / Tool Executor
user_proxy = autogen.UserProxyAgent(
    name="Admin",
    is_termination_msg=lambda x: "TERMINATE" in x.get("content", "").upper(),
    human_input_mode="NEVER",
    max_consecutive_auto_reply=10,
    code_execution_config={"use_docker": False},
    # Register both tools here
    function_map={
        "web_search_tool": web_search_tool,
        "save_final_note": save_final_note,
    },
)

# 2. Researcher Agent (The data collector/LangGraph's Researcher Node)
researcher = autogen.AssistantAgent(
    name="Researcher",
    llm_config={"config_list": config_list_groq},
    system_message=f"""
    You are the RESEARCHER AGENT. Your only job is to gather accurate, factual information.
    You MUST use the 'web_search_tool' for every research request you receive.
    Output your findings as concise, factual bullet points.
    After delivering your notes, explicitly address the 'Executor' to review your work and decide on the next step.
    Your response structure must be: [Bullet Points] followed by a line asking for Executor review.
    """,
)

# 3. Executor Agent (The reviewer/LangGraph's Executor Node)
executor = autogen.AssistantAgent(
    name="Executor",
    llm_config={"config_list": config_list_groq},
    system_message=f"""
    You are the EXECUTOR AGENT. Your role is to review and synthesize the 'Researcher's' notes.
    Synthesize all notes into a single, clean, structured final report.
    Then, you MUST use the 'save_final_note' tool to save the polished report.
    Once the note is saved, your final message to the Admin must be ONLY the word 'TERMINATE'.
    If the notes are insufficient, you must reply with a request to the 'Researcher' for more detail on a specific sub-topic, but we will assume one round is enough for this example.
    """,
)

# --- Define Group Chat / Supervisor (LangGraph's Supervisor Node) ---

# This GroupChat and Manager implements the Hierarchical Team Pattern.
# The manager (Supervisor) handles routing between Researcher and Executor.
groupchat = autogen.GroupChat(
    agents=[user_proxy, researcher, executor], 
    messages=[], 
    max_round=15,
    # This setting enables the manager (Supervisor) to choose the next agent, 
    # replicating the LangGraph routing logic.
    speaker_selection_method="auto", 
)

# The GroupChatManager acts as the Supervisor/Router
manager = autogen.GroupChatManager(
    groupchat=groupchat, 
    llm_config={"config_list": config_list_groq},
    system_message="""
    You are the Supervisor. Your task is to manage the flow:
    1. Start: Send task to the 'Researcher'.
    2. After Researcher: Send notes to the 'Executor'.
    3. After Executor uses tool: Check for 'TERMINATE' signal.
    """
)


# --- Run the Task ---
if __name__ == "__main__":
    
    research_topic = "Current status and major challenges in the field of quantum computing."
    
    print("="*60)
    print(f"Starting Groq/AutoGen Workflow (LangGraph Clone) for: {research_topic}")
    print("="*60)
    
    # Initiate the conversation with the Admin (user_proxy)
    user_proxy.initiate_chat(
        manager,
        message=f"Research the following: {research_topic}. The final output must be a clean, structured note saved using the tool.",
    )