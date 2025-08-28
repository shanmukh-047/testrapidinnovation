class MCPClient:
    async def search(self, query: str):
        return {"summary": f"Stub result for {query}"}

    async def generate_image(self, prompt: str):
        return {"url": f"stub_image_for_{prompt}"}