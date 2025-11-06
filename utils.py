"""
通用工具函数
提供路径、文件操作等辅助功能
"""

import os
import tempfile

def get_temp_dir() -> str:
    """获取临时目录路径"""
    return tempfile.gettempdir()

def ensure_dir_exists(dir_path: str):
    """确保目录存在"""
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)

def get_template_path() -> str:
    """获取模板文件目录路径"""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates')