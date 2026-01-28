import os

class DefaultConfig:
    """ Bot Configuration """
    
    # Azure AI Search (Cognitive Search) Settings
    SEARCH_ENDPOINT = os.environ.get("SEARCH_ENDPOINT", "")
    SEARCH_KEY = os.environ.get("SEARCH_KEY", "")
    SEARCH_INDEX = os.environ.get("SEARCH_INDEX", "microscope-manual-index")

    # Azure OpenAI Settings
    OPENAI_ENDPOINT = os.environ.get("OPENAI_ENDPOINT", "")
    OPENAI_KEY = os.environ.get("OPENAI_KEY", "")
    OPENAI_DEPLOYMENT_MODEL = os.environ.get("OPENAI_DEPLOYMENT_MODEL", "gpt-35-turbo")
    OPENAI_API_VERSION = os.environ.get("OPENAI_API_VERSION", "2023-05-15")

    # Azure Bot Service Settings
    # NOTE: For local testing with Bot Framework Emulator, these can be empty.
    # For Azure deployment, these are required.
    APP_ID = os.environ.get("MicrosoftAppId", "")
    APP_PASSWORD = os.environ.get("MicrosoftAppPassword", "")