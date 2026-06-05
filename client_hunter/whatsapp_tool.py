# -*- coding: utf-8 -*-
"""
WhatsApp 快速消息发送器 + 客户初始化脚本
"""

import os
import sys
import webbrowser
import urllib.parse
import json
from datetime import datetime

# 确保client目录存在
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CLIENTS_DIR = os.path.join(BASE_DIR, '..', 'clients')
os.makedirs(CLIENTS_DIR, exist_ok=True)

def send_whatsapp(phone, message):
    """在浏览器中打开 WhatsApp Web 发送消息"""
    encoded = urllib.parse.quote(message)
    url = f"https://web.whatsapp.com/send?phone={phone}&text={encoded}"
    print(f"  正在打开 WhatsApp Web...")
    print(f"  号码: {phone}")
    webbrowser.open(url)
    print(f"  ✅ WhatsApp 已打开，请按 Enter 发送")

def quick_init():
    """快速初始化 - 生成所有需要的目录和文件"""
    print("\n  正在初始化玖树电子外贸客户搜索工具...\n")
    
    # 目录
    dirs = [
        os.path.join(BASE_DIR, '..', 'clients'),
        os.path.join(BASE_DIR, '..', 'logs'),
        os.path.join(BASE_DIR, '..', 'exports'),
    ]
    for d in dirs:
        os.makedirs(d, exist_ok=True)
        print(f"  ✓ 创建目录: {d}")
    
    # 生成Excel
    print("\n  正在生成客户管理追踪表...")
    try:
        from crm_generator import generate_crm_excel
        generate_crm_excel(os.path.join(BASE_DIR, '..'))
    except Exception as e:
        print(f"  ⚠️ 生成Excel失败: {e}")
    
    # 生成邮件模板
    print("\n  正在生成邮件模板库...")
    try:
        from email_templates import save_templates
        save_templates()
    except Exception as e:
        print(f"  ⚠️ 生成模板失败: {e}")
    
    print(f"\n  {'='*50}")
    print(f"  初始化完成！")
    print(f"  {'='*50}")
    print(f"\n  文件结构:")
    print(f"  to b外贸客户挖掘/")
    print(f"  ├── client_hunter/")
    print(f"  │   ├── hunter.py          (主搜索工具)")
    print(f"  │   ├── email_templates.py (邮件模板)")
    print(f"  │   ├── email_templates.json (模板数据)")
    print(f"  │   ├── crm_generator.py   (CRM表格生成)")
    print(f"  │   └── whatsapp_tool.py   (WhatsApp工具)")
    print(f"  ├── clients/")
    print(f"  │   ├── clients.json       (客户数据库)")
    print(f"  │   └── clients.csv        (CSV导出)")
    print(f"  ├── 客户管理追踪表.xlsx     (客户管理表)")
    print(f"  └── 玖树外贸获客指南.md      (操作指南)")
    print()

def show_guide():
    """显示快速上手指南"""
    guide = """
╔══════════════════════════════════════════════════════════╗
║         玖树电子 · 外贸获客快速上手指南                    ║
╚══════════════════════════════════════════════════════════╝

🚀 第一步: 搜索客户
   python client_hunter/hunter.py
   → 选择 [1] 全渠道搜索
   → 输入产品关键词: medical cable, EV cable, charging pile cable
   → 输入目标国家: USA, Germany, UK, Japan

📧 第二步: 跟进客户
   搜索完成后，用客户数据库中的邮箱发送开发信
   推荐使用:
   - 美国市场: 模板 #2 (简洁版)
   - 德国市场: 模板 #3 (德文版)
   - 日本市场: 模板 #4 (日文版)
   - 所有市场跟进: 模板 #5 → #6

📊 第三步: 管理客户
   用"客户管理追踪表.xlsx"追踪每个客户状态
   状态流程: new → contacted → interested → quoted → negotiating → converted

💡 快速市场入口
   → USA:     医疗线缆 + 3C数据线 (高需求)
   → Germany: 工业线缆 + 机器人线 (品质优先)
   → Japan:   医疗线缆 (品质+精度)
   → UK:      医疗线缆 (NHS供应链)

📌 低成本获客要点
   1. 每天搜2个行业+2个国家，逐步积累数据库
   2. 先用免费邮箱验证工具 (hunter.io/snov.io)
   3. LinkedIn + Email 组合拳，转化率提升3倍
   4. WhatsApp 针对东南亚/中东/南美客户
   5. 跟进3次无回复再标记"lost"

🎯 你的独特优势
   ✓ 产品覆盖广 (4大产品线)
   ✓ 支持定制 (客制化)
   ✓ 灵活MOQ
   ✓ ISO认证 + RoHS/REACH
   ✓ 15-25天交期
    """
    print(guide)

if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == 'init':
            quick_init()
        elif sys.argv[1] == 'guide':
            show_guide()
        elif sys.argv[1] == 'whatsapp':
            if len(sys.argv) > 3:
                send_whatsapp(sys.argv[2], sys.argv[3])
            else:
                print("用法: python whatsapp_tool.py whatsapp <phone> <message>")
    else:
        quick_init()
