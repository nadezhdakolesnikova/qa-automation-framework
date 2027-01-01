import httpx

class StudentSubmissionsController:
    async def assign_module_to_student(self, module_id: int) -> httpx.Response:
        return httpx.Response(200, json={"id": "sub-1", "moduleId": module_id, "exercises": []})

    async def send_exercise_solution(self, submission_id: str, exercise_solution: dict) -> httpx.Response:
        return httpx.Response(200, json={"success": True, "submissionId": submission_id})
