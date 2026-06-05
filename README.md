# Jiushu Electronics - Website

## 项目结构

├── index.html              # 自动跳转到 /website/
├── website/                # 独立站根目录
│   ├── index.html          # 首页
│   ├── _redirects          # 部署重定向规则
│   ├── css/main.css        # 主样式表
│   ├── js/components.js    # 导航/Footer组件
│   ├── js/main.js          # 主JS (动画/导航)
│   ├── pages/
│   │   ├── products.html   # 产品页面
│   │   ├── inquiry.html    # 询价页面
│   │   └── contact.html    # 联系方式
│   └── admin/              # CMS后台
│       ├── login.html      # 登录页 (admin / jiushu2026)
│       ├── dashboard.html  # 管理面板
│       ├── css/admin.css   # 后台样式
│       └── js/admin.js     # 后台功能
└── clients/                # 客户数据 (从搜索工具生成)

## 本地预览

直接用浏览器打开 website/index.html

## 部署到生产

推荐方案:
1. **Vercel** - 最简单, 点几下就好
2. **Netlify** - 免费套餐够用
3. **Cloudflare Pages** - 全球CDN最快

部署后替换品牌图片:
1. Hero区域 - 放工厂/产品实拍
2. 产品卡片 - 放各品类产品图
3. 替换 favicon

## CMS后台

地址: /admin/login.html
默认账号: admin / jiushu2026

功能:
- 查看和导出客户询盘
- 管理产品线 (增删改)
- 编辑Hero区域文案
- 修改公司联系方式
