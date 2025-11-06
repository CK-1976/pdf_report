"""
PDF生成核心模块
提供HTML转PDF功能
"""

from weasyprint import HTML, CSS
from jinja2 import Environment, FileSystemLoader
import os

# 初始化Jinja2环境
templates_env = Environment(loader=FileSystemLoader(searchpath="./templates"))

def generate_pdf(report_data: dict) -> bytes:
    """生成PDF字节流"""
    # 渲染HTML模板
    template = templates_env.get_template("report_template.html")
    html_content = template.render(report_data=report_data)
    
    # 转换为PDF
    html = HTML(string=html_content)
    css = CSS(string='@page { margin: 2cm; }')
    return html.write_pdf(stylesheets=[css])