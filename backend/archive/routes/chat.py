from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from llm import generate_single_batch

router = APIRouter()

# Schema representing incoming frontend request payload parameters
class ExamRequest(BaseModel):
    subject: str
    stream: str
    quantity: int

@router.post("/generate-exam")
async def generate_exam_endpoint(request: ExamRequest):
    try:
        final_exam_content = ""
        questions_per_batch = 5
        total_questions = request.quantity
        
        # Sequentially loop through generations 5 questions at a time
        for start_num in range(1, total_questions + 1, questions_per_batch):
            current_batch_size = min(questions_per_batch, (total_questions - start_num) + 1)
            
            # Execute targeted query to backend model
            batch_output = generate_single_batch(
                subject=request.subject,
                stream=request.stream,
                question_count=current_batch_size,
                start_num=start_num
            )
            
            final_exam_content += batch_output + "\n\n"
            
        return {"success": True, "exam_data": final_exam_content.strip()}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))