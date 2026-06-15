from app.services.model_router import model_router
from app.services.memory_manager import memory_manager
from app.services.automation_service import automation_service

class AgentRouter:
    """
    The main brain of ALEX.
    It receives user input and decides whether to:
    1. Query memory.
    2. Automate a system task.
    3. Perform web research.
    4. Respond directly using the ModelRouter.
    """
    
    async def process_input(self, user_input: str) -> str:
        """
        Analyze input to determine intent.
        Routes to Automation, Memory, or Chat.
        """
        user_input_lower = user_input.lower()
        
        # 1. Automation Routing
        if "open notepad" in user_input_lower:
            return automation_service.open_application("notepad")
        elif "take screenshot" in user_input_lower:
            return automation_service.take_screenshot("alex_screenshot.png")
            
        # 2. Memory Routing
        if "remember that" in user_input_lower:
            fact = user_input_lower.replace("remember that", "").strip()
            await memory_manager.save_fact(user_id="default_user", fact_text=fact)
            return f"I have committed that to memory: '{fact}'"
            
        if "what did i say" in user_input_lower or "do you remember" in user_input_lower:
            context = await memory_manager.recall_context(user_id="default_user", query=user_input)
            if context:
                return f"I recall this: {context}"
            else:
                return "I don't have any relevant memories for that."

        # 3. Chat Routing
        requires_cloud = "search" in user_input_lower or "complex" in user_input_lower
        
        # Inject memory context if available
        context = await memory_manager.recall_context(user_id="default_user", query=user_input, n_results=1)
        prompt_with_context = f"Context: {context}\n\nUser: {user_input}" if context else user_input
        
        response = await model_router.generate_response(prompt_with_context, requires_cloud)
        return response

agent_router = AgentRouter()
