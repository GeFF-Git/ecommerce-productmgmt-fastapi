from typing import TypedDict, AsyncGenerator
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, SystemMessage

from src.app.domain.interfaces.ai_provider import IAIProvider
from src.app.core.config import settings

# 1. Define the State of our Graph
class AgentState(TypedDict):
    prompt: str
    response: str

class LangGraphProvider(IAIProvider):
    def __init__(self):
        # Initialize the Local LLM via LangChain
        self.llm = ChatOllama(
            base_url=settings.LOCAL_AI_BASE_URL,
            model=settings.LOCAL_AI_MODEL_NAME,
            temperature=0.7
        )
        # Compile the graph once during initialization
        self.graph = self._build_graph()

    def _build_graph(self):
        """Builds the LangGraph workflow"""
        
        # Node: The function that calls the model
        async def call_model(state: AgentState):
            messages = [
                SystemMessage(content="You are a helpful ecommerce assistant."),
                HumanMessage(content=state["prompt"])
            ]
            result = await self.llm.ainvoke(messages)
            return {"response": result.content}

        # Build Graph
        workflow = StateGraph(AgentState)
        workflow.add_node("generator", call_model)
        workflow.set_entry_point("generator")
        workflow.add_edge("generator", END)
        
        return workflow.compile()

    async def generate_text(self, prompt: str, max_tokens: int = 500) -> str:
        """
        Invokes the graph to generate text.
        """
        inputs = {"prompt": prompt}
        # ainvoke returns the final state
        result = await self.graph.ainvoke(inputs)
        return result.get("response", "")

    async def stream_text(self, prompt: str) -> AsyncGenerator[str, None]:
        """
        Streams the output from the graph.
        """
        inputs = {"prompt": prompt}
        
        # 'astream' yields events. We filter for the generation node's updates.
        async for event in self.graph.astream(inputs, stream_mode="updates"):
            for node_name, node_output in event.items():
                if "response" in node_output:
                    # In a real streaming scenario with LangGraph, you might 
                    # stream tokens directly from the LLM within the node.
                    # For simplicity here, we return the chunk if available.
                    yield node_output["response"]