"""
MCP实现 - 使用 FastMCP 框架
访问: http://localhost:8001
"""

from fastmcp import FastMCP
from pydantic import BaseModel
from typing import Dict
from mock_data import get_report_data
from pdf_generator import generate_pdf
import base64

# 初始化 FastMCP 应用
mcp = FastMCP('MCP PDF报告生成服务')

class ReportRequest(BaseModel):
    """报告请求模型"""
    report_id: str

@mcp.tool(name="generate_pdf_report")
def generate_pdf_tool(request: ReportRequest) -> Dict[str, str]:
    """
    生成流域模型PDF报告
    Args:
        request: 包含report_id的请求
    Returns:
        包含PDF数据的字典
    """
    try:
        # 获取报告数据
        report_data = get_report_data(request.report_id)
        
        # 生成PDF
        pdf_bytes = generate_pdf(report_data)
        
        # 转换为Base64 (MCP通常传输文本数据)
        pdf_base64 = base64.b64encode(pdf_bytes).decode('utf-8')
        
        return {
            "status": "success",
            "report_id": request.report_id,
            "pdf_data": pdf_base64,
            "filename": f"report_{request.report_id}.pdf",
            "content_type": "application/pdf"
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"生成PDF失败: {str(e)}"
        }

if __name__ == "__main__":
    import uvicorn
    # 直接使用uvicorn运行FastMCP应用
    mcp.run(transport="http", port=8001)