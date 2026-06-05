# -*- coding: utf-8 -*-
import os
try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    OK = True
except ImportError:
    OK = False

def generate(output_dir="."):
    if not OK:
        csv_path = os.path.join(output_dir, "clients.csv")
        with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
            f.write("序号,公司名称,网站,行业,国家,邮箱,电话,联系人,来源,备注,状态,找到日期\n")
        return csv_path
    wb = Workbook()
    ws = wb.active
    ws.title = "客户列表"
    hf = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    hf2 = PatternFill(start_color="2E75B6", end_color="2E75B6", fill_type="solid")
    hf3 = PatternFill(start_color="548235", end_color="548235", fill_type="solid")
    hf4 = PatternFill(start_color="BF8F00", end_color="BF8F00", fill_type="solid")
    hfont = Font(name="Arial", size=11, bold=True, color="FFFFFF")
    bfont = Font(name="Arial", size=10)
    tb = Border(left=Side("thin","D9D9D9"), right=Side("thin","D9D9D9"), top=Side("thin","D9D9D9"), bottom=Side("thin","D9D9D9"))
    headers = ["序号","公司名称","网站","行业","国家","邮箱","电话","联系人","来源","备注","状态","找到日期","首次跟进","跟进次数","最后跟进","意向等级"]
    cw = [6,30,35,16,12,35,16,14,12,25,10,14,14,10,14,10]
    for c, (h, w) in enumerate(zip(headers, cw), 1):
        cell = ws.cell(row=1, column=c, value=h)
        cell.fill = hf; cell.font = hfont; cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True); cell.border = tb
        ws.column_dimensions[get_column_letter(c)].width = w
    ws.freeze_panes = "A2"; ws.auto_filter.ref = "A1:P1"
    # Sheet 2
    ws2 = wb.create_sheet("跟进记录")
    fh = ["日期","客户名称","联系方式","跟进方式","跟进内容","客户反馈","下一步行动","负责人"]
    fw = [14,25,30,12,40,30,30,15]
    for c, (h, w) in enumerate(zip(fh, fw), 1):
        cell = ws2.cell(row=1, column=c, value=h)
        cell.fill = hf2; cell.font = hfont; cell.alignment = Alignment(horizontal="center", vertical="center"); cell.border = tb
        ws2.column_dimensions[get_column_letter(c)].width = w
    ws2.freeze_panes = "A2"; ws2.auto_filter.ref = "A1:H1"
    # Sheet 3: 市场策略
    ws3 = wb.create_sheet("市场策略")
    sd = [["目标市场","推荐产品线","最佳触达时间","首选渠道","邮件语言","价格策略","注意事项"],
          ["USA","医疗线缆/3C/EV线","美东9-11AM","LinkedIn+Email","英文简洁","中等价位","UL认证重要"],
          ["Germany","工业线/机器人线/医疗","德国9-10AM","Email+Xing","德/英文","高品质中等价","TUV/VDE加分"],
          ["UK","医疗线缆/3C数码","伦敦10-12AM","Email+LinkedIn","英文正式","中等价位","BS标准"],
          ["Japan","医疗线/传感器线","东京10-11AM","Email+商社","日/英文","高品质合理价","长期关系"],
          ["Korea","EV充电桩线/数据线","首尔9-10AM","Email+LinkedIn","英/韩文","竞争性价格","快节奏"],
          ["Australia","医疗线/充电桩","悉尼9-11AM","Email","英文友好","中高价位","QA关键"],
          ["Southeast Asia","3C数据线/医疗线","当地9-10AM","WhatsApp+Email","英文简单","低价策略","快速响应"]]
    for c, h in enumerate(sd[0], 1):
        cell = ws3.cell(row=1, column=c, value=h)
        cell.fill = hf3; cell.font = hfont; cell.border = tb; cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    for ri, row in enumerate(sd[1:], 2):
        for ci, val in enumerate(row, 1):
            cell = ws3.cell(row=ri, column=ci, value=val)
            cell.font = bfont; cell.border = tb; cell.alignment = Alignment(vertical="center", wrap_text=True)
        ws3.row_dimensions[ri].height = 35
    for col, w in zip("ABCDEFG", [16,28,20,18,14,18,22]):
        ws3.column_dimensions[col].width = w
    # Sheet 4: 邮件模板速查
    ws4 = wb.create_sheet("邮件模板速查")
    mh = ["编号","模板名称","适用市场","主题行","关键要素"]
    mw = [8,22,16,40,40]
    for c, (h, w) in enumerate(zip(mh, mw), 1):
        cell = ws4.cell(row=1, column=c, value=h)
        cell.fill = hf4; cell.font = hfont; cell.alignment = Alignment(horizontal="center", vertical="center"); cell.border = tb
        ws4.column_dimensions[get_column_letter(c)].width = w
    templates = [
        ["1","首封-价值导向","欧美","Custom Cable Solutions for [Company]","ISO 9001 + 4大产品线 + 定制化 + 灵活MOQ"],
        ["2","首封-简洁版","北美","Cable sourcing? We make it easy.","一句话介绍+产品列表+C2A"],
        ["3","德国版","德国/德语区","Qualitats-Kabellosungen fur [Company]","德文+品质+认证"],
        ["4","日本版","日本","ケーブル製造 [Company] 様へのご提案","日文+敬语+产品线"],
        ["5","第一次跟进","所有","Re: Cable Solutions for [Company]","3天后+降低成本案例"],
        ["6","第二次跟进","所有","Quick sample comparison","对比现有供应商+无风险"],
        ["7","WhatsApp","即时通讯","(无主题)","一句话+产品+认证+MOQ"],
    ]
    for ri, row in enumerate(templates, 2):
        for ci, val in enumerate(row, 1):
            cell = ws4.cell(row=ri, column=ci, value=val)
            cell.font = bfont; cell.border = tb; cell.alignment = Alignment(vertical="center", wrap_text=True)
    ws4.freeze_panes = "A2"
    filepath = os.path.join(output_dir, "客户管理追踪表.xlsx")
    wb.save(filepath)
    print(f"Excel saved: {filepath}")
    return filepath

if __name__ == "__main__":
    generate(".")
