"""
模拟流域模型数据
根据报告ID生成对应的测试数据
"""

import random
from datetime import datetime, timedelta

def get_report_data(report_id: str) -> dict:
    """根据报告ID获取模拟数据"""
    now = datetime.now()
    
    # 有超标问题的报告
    if "issue" in report_id.lower():
        return {
            "report_id": report_id,
            "generation_time": now.strftime("%Y-%m-%d %H:%M:%S"),
            "current_status": {
                "overall_compliance": False,
                "non_compliant_sections": [
                    {"name": "断面A001", "indicator": "COD", "value": 35.5, "threshold": 30.0},
                    {"name": "断面B002", "indicator": "氨氮", "value": 2.1, "threshold": 1.5}
                ]
            },
            "sources": [
                {"name": "工厂X", "contribution": 45.2, "block": "上游区块1", "type": "工业废水"},
                {"name": "生活区Y", "contribution": 30.1, "block": "中游区块2", "type": "生活污水"}
            ],
            "prediction": {
                "risk": True,
                "indicator": "COD",
                "peak_time": (now + timedelta(days=3)).strftime("%Y-%m-%d"),
                "peak_value": 38.5
            },
            "simulation": {
                "target": "断面A001",
                "requirements": [
                    {"section": "上游断面U001", "indicator": "COD", "value": 25.0},
                    {"section": "上游断面U002", "indicator": "氨氮", "value": 1.0}
                ]
            }
        }
    # 无问题的报告
    else:
        return {
            "report_id": report_id,
            "generation_time": now.strftime("%Y-%m-%d %H:%M:%S"),
            "current_status": {
                "overall_compliance": True,
                "non_compliant_sections": []
            },
            "sources": [],
            "prediction": {
                "risk": False,
                "indicator": None,
                "peak_time": None,
                "peak_value": None
            },
            "simulation": None
        }