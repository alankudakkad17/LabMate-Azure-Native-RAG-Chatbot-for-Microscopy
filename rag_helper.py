from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from openai import AzureOpenAI
from config import DefaultConfig

class RagService:
    def __init__(self, config: DefaultConfig):
        self.config = config
        
        # Initialize Azure AI Search Client
        self.search_client = SearchClient(
            endpoint=self.config.SEARCH_ENDPOINT,
            index_name=self.config.SEARCH_INDEX,
            credential=AzureKeyCredential(self.config.SEARCH_KEY)
        )

        # Initialize Azure OpenAI Client
        self.openai_client = AzureOpenAI(
            azure_endpoint=self.config.OPENAI_ENDPOINT,
            api_key=self.config.OPENAI_KEY,
            api_version=self.config.OPENAI_API_VERSION
        )

    def get_answer(self, user_question):
        try:
            # 1. Retrieve relevant docs from Azure AI Search
            # We select top 3 chunks to fit in the context window
            results = self.search_client.search(search_text=user_question, top=3)
            
            # Combine the content of the retrieved docs
            context = "\n".join([doc['content'] for doc in results])
            
            if not context:
                return "I couldn't find any information on that in the manuals."

            # 2. Generate Answer with Azure OpenAI
            system_prompt = "You are a helpful assistant for ZEISS microscopy. Use the provided context to answer the question."
            user_prompt = f"Context:\n{context}\n\nQuestion: {user_question}"
            
            response = self.openai_client.chat.completions.create(
                model=self.config.OPENAI_DEPLOYMENT_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ]
            )
            return response.choices[0].message.content
            
        except Exception as e:
            print(f"Error in RAG pipeline: {e}")
            return "Sorry, I encountered an error while processing your request."