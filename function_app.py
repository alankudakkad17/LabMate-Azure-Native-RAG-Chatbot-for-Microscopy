import azure.functions as func
from botbuilder.core import BotFrameworkAdapter, BotFrameworkAdapterSettings
from bot import LabMateBot
from config import DefaultConfig
import asyncio

# 1. Load Configuration
CONFIG = DefaultConfig()

# 2. Initialize Bot Adapter Settings
SETTINGS = BotFrameworkAdapterSettings(CONFIG.APP_ID, CONFIG.APP_PASSWORD)
ADAPTER = BotFrameworkAdapter(SETTINGS)

# 3. Initialize the Bot
BOT = LabMateBot(CONFIG)

# 4. Define the Azure Function
app = func.FunctionApp()

@app.route(route="messages", methods=["POST"])
async def messages(req: func.HttpRequest) -> func.HttpResponse:
    if "application/json" in req.headers["Content-Type"]:
        body = req.get_json()
    else:
        return func.HttpResponse("Invalid Content-Type", status_code=415)

    # This function is called by the Adapter to process the turn
    async def aux_func(turn_context):
        await BOT.on_turn(turn_context)

    try:
        # Check Authorization header (required for Azure Bot Service integration)
        auth_header = req.headers.get("Authorization", "")
        
        # Process the activity
        await ADAPTER.process_activity(body, auth_header, aux_func)
        
        return func.HttpResponse(status_code=200)
    except Exception as e:
        return func.HttpResponse(f"Error: {str(e)}", status_code=500)