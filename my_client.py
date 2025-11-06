import asyncio
import base64
from fastmcp import Client

client = Client("http://localhost:8001/mcp")

async def test_mcp():
    
    async with client:
        result = await client.call_tool(
            "generate_pdf_report",
            arguments={
                "request": {  
                    "report_id": "report_issue_001"
                }
                }
        )
        content = result.structured_content
        if content["status"] == "success":
            pdf_data = content["pdf_data"]
            filename = content.get("filename", "report_output.pdf")
            
            # 解码 Base64 并保存为 PDF 文件
            pdf_bytes = base64.b64decode(pdf_data)
            with open(filename, "wb") as f:
                f.write(pdf_bytes)
            print(f"PDF 已保存为: {filename}")
        else:
            print("生成失败:", result.get("message", "未知错误"))

asyncio.run(test_mcp())