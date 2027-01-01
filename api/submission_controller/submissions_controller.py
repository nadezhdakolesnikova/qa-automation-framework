import httpx

class SubmissionController:
    async def get_all_module_solutions(self, module_id: int) -> httpx.Response:
        return httpx.Response(200, json={"items": []})

