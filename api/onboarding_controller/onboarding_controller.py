import httpx

class OnboardingApiController:
    async def open_module(self, module_id: int) -> httpx.Response:
        return httpx.Response(200, json={"id": module_id, "status": "OPEN"})

    async def get_module_properties(self, module_id: int) -> httpx.Response:
        return httpx.Response(200, json={"id": module_id, "status": "OPEN"})
