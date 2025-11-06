"""
FastAPI实现 - PDF报告生成服务
访问: http://localhost:8000/generate-pdf/{report_id}
http://localhost:8000/generate-pdf/report_issue_001
"""

from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
import io
from mock_data import get_report_data
from pdf_generator import generate_pdf

app = FastAPI()

@app.get("/generate-pdf/{report_id}")
async def generate_pdf_endpoint(report_id: str):
    """生成并返回PDF报告"""
    try:
        # 获取模拟数据
        report_data = get_report_data(report_id)
        
        # 生成PDF
        pdf_bytes = generate_pdf(report_data)
        
        # 返回PDF流
        return StreamingResponse(
            io.BytesIO(pdf_bytes),
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename=report_{report_id}.pdf"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"生成PDF失败: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)