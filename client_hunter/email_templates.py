# -*- coding: utf-8 -*-
import json, os

TEMPLATES_FILE = os.path.join(os.path.dirname(__file__), "email_templates.json")

TEMPLATES = {
    "1_initial": {
        "name": "首封开发信 - 价值导向",
        "best_for": "欧美市场",
        "subject": "Custom Cable Solutions for [Company] - Jiushu Electronics",
        "body": "Hi [First Name],\n\nI was looking at [Company] and noticed you operate in [Industry].\n\nWe are Jiushu Electronics, an ISO 9001 certified cable manufacturer in China.\n\nWe specialize in:\n- Medical cables (ECG, EEG, patient monitor, MRI)\n- Industrial cables (sensor, drag chain, robot control)\n- EV charging cables (high-voltage, charging pile)\n- 3C digital cables (USB-C, braided, VR/AR)\n\nWhy us:\n- Fully customizable: length, color, connectors, branding\n- ISO 9001 certified | RoHS/REACH compliant\n- 2000 sqm factory with in-house testing\n- Flexible MOQ | 15-25 day lead time\n\nHappy to send catalog + samples.\n\nBest,\n[Your Name]\nDongguan Jiushu Electronic Technology Co., Ltd\n+86 13652636811"
    },
    "2_short": {
        "name": "首封 - 超简洁",
        "best_for": "北美/LinkedIn",
        "subject": "Cable sourcing? We make it easy.",
        "body": "Hi [First Name],\n\nQuick intro: Jiushu Electronics, ISO 9001 cable manufacturer in China.\n\nSpecialties:\n- Medical cables\n- Industrial automation cables\n- EV charging cables\n- Custom data cables\n\nFully customizable, flexible MOQ, fast delivery.\n\nCatalog + free sample?\n\nBest,\n[Your Name]\n+86 13652636811"
    },
    "3_german": {
        "name": "德国市场专用",
        "best_for": "德国/德语区",
        "subject": "Qualitats-Kabellosungen fur [Company]",
        "body": "Sehr geehrte/r [Last Name],\n\nWir von Jiushu Electronics sind ein ISO 9001-zertifizierter Kabelhersteller aus China.\n\nSchwerpunkte:\n- Medizinkabel (EKG, EEG, Patientenmonitore)\n- Industriekabel (Sensor-, Schleppketten-, Robotersteuerkabel)\n- EV-Ladekabel (Hochspannungs-, Ladestationskabel)\n- Kundenspezifische Datenkabel\n\nAlle konfigurierbar, flexible Mindestmengen.\n\nInteresse an Katalog?\n\nMit freundlichen Gruben,\n[Your Name]"
    },
    "4_japanese": {
        "name": "日本市场专用",
        "best_for": "日本客户",
        "subject": "ケーブル製造 [Company] 様へのご提案",
        "body": "[Last Name] 様\n\n突然のご連絡失礼します。中国东莞の玖樹電子科技有限公司です。\n\nISO 9001認証取得、専門ケーブルメーカー：\n- 医療機器ケーブル\n- 産業用ケーブル\n- EV充電ケーブル\n- 3Cデジタルケーブル\n\n完全カスタマイズ可能、少量ロット対応。\n\nカタログをご送付します。\n\n[Your Name]"
    },
    "5_followup1": {
        "name": "第一次跟进 - 3天后",
        "best_for": "所有市场",
        "subject": "Re: Cable Solutions for [Company]",
        "body": "Hi [First Name],\n\nFollowing up on my previous email.\n\nWe recently helped a similar company cut costs ~20% while improving delivery.\n\nWant a 1-page overview?\n\nBest,\n[Your Name]"
    },
    "6_followup2": {
        "name": "第二次跟进 - 1周后",
        "best_for": "所有市场",
        "subject": "Quick sample comparison",
        "body": "Hi [First Name],\n\nIf you are sourcing cables from [region], I can send a side-by-side comparison:\n\nCurrent supplier vs. Jiushu - same specs, same quality, better price.\n\nNo obligation.\n\nBest,\n[Your Name]"
    },
    "7_whatsapp": {
        "name": "WhatsApp简短开发",
        "best_for": "即时通讯",
        "body": "Hi [First Name]! This is [Your Name] from Jiushu Electronics - custom cable manufacturer (medical, industrial, EV, 3C). ISO 9001 | Flexible MOQ | 15-25 day delivery. Catalog ready! Best, [Your Name]"
    }
}

def save():
    with open(TEMPLATES_FILE, "w", encoding="utf-8") as f:
        json.dump(TEMPLATES, f, ensure_ascii=False, indent=2)
    print(f"Saved: {TEMPLATES_FILE}")

if __name__ == "__main__":
    save()
