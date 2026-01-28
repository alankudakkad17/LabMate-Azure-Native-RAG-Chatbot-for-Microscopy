from botbuilder.core import ActivityHandler, TurnContext
from botbuilder.schema import ChannelAccount
from rag_helper import RagService
from config import DefaultConfig

class LabMateBot(ActivityHandler):
    def __init__(self, config: DefaultConfig):
        self.config = config
        self.rag = RagService(config)

    async def on_message_activity(self, turn_context: TurnContext):
        # Notify user that the bot is working (good UX)
        await turn_context.send_activity("Thinking...")
        
        user_text = turn_context.activity.text
        
        # Get answer from RAG service (synchronous call wrapped in async if needed)
        # Note: In heavy production, run this in a thread executor to avoid blocking the loop
        answer = self.rag.get_answer(user_text)
        
        # Send response back to user
        await turn_context.send_activity(answer)

    async def on_members_added_activity(self, members_added: list[ChannelAccount], turn_context: TurnContext):
        # Welcomes new users when they join the chat
        for member in members_added:
            if member.id != turn_context.activity.recipient.id:
                await turn_context.send_activity("Hello! I am LabMate. Ask me anything about the microscope manuals.")