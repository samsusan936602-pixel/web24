# EdgeCraft — Knife & EDC Maintenance 独立站

## 项目概述

**品牌**: EdgeCraft
**Slogan**: Preserve What You Carry
**定位**: Premium Tools & Organization For Knife Collectors And EDC Enthusiasts
**公司**: 美国科罗拉多州
**方向**: 保养、整理、展示、收纳、维护体验（非刀具/武器/战术）

## 技术栈

- **框架**: Next.js 16.2.11 (App Router) + React 19
- **样式**: Tailwind CSS v4 (@tailwindcss/postcss)
- **动画**: Framer Motion
- **图标**: react-icons (Feather Icons + Font Awesome 6)
- **状态**: React Context + localStorage (CartContext, AuthContext)
- **数据**: 静态 JSON (src/lib/scraped_products.json) — 121个真实产品
- **构建**: `node node_modules/next/dist/bin/next build --webpack`（此环境SWC原生绑定不兼容，需用webpack模式）

## 启动命令

```bash
# 开发
node node_modules/next/dist/bin/next dev --webpack

# 构建
node node_modules/next/dist/bin/next build --webpack

# 验证数据
python scripts/validate.py
```

## 配色系统

| 角色 | 名称 | HEX |
|---|---|---|
| 主背景 | Matte Black | #1A1A1A |
| 辅助背景 | Charcoal | #2A2A2A |
| 木质 | Walnut | #5C4033 |
| 皮革 | Leather Brown | #8B5E3C |
| 钢灰 | Steel Gray | #71797E |
| 亮钢 | Brushed Steel | #B8B8B8 |
| 奶油 | Cream | #F5F0E8 |
| 金铜 | Antique Brass | #C9A961 |
| 深锈 | Russet | #6B3410 |

## 文件结构

```
src/
├── app/
│   ├── layout.tsx              # 根布局 (字体 + Provider 注入)
│   ├── page.tsx                # 首页
│   ├── globals.css             # 全局样式 + Tailwind 主题 + 动画
│   ├── shop/
│   │   ├── page.tsx            # 全部商品 (筛选/排序/搜索/价格)
│   │   ├── [category]/
│   │   │   └── page.tsx        # 分类页
│   │   │   └── [slug]/
│   │   │       └── page.tsx    # 产品详情页
│   ├── bundles/page.tsx        # Gift Sets 套装页
│   ├── learn/
│   │   ├── page.tsx            # 博客列表
│   │   └── [slug]/page.tsx     # 博客文章
│   ├── about/page.tsx          # 品牌故事
│   ├── login/page.tsx          # 登录
│   ├── register/page.tsx       # 注册
│   ├── cart/page.tsx           # 购物车页
│   ├── checkout/page.tsx       # 结账 (三步骤)
│   ├── account/page.tsx        # 用户中心
│   └── policies/
│       ├── returns/page.tsx    # 退换货政策 (7天)
│       ├── privacy/page.tsx    # 隐私政策 (CPA+CCPA)
│       ├── terms/page.tsx      # 服务条款 (科州法)
│       └── shipping/page.tsx   # 运输政策
├── components/
│   ├── layout/
│   │   ├── Header.tsx          # 导航栏 (搜索/购物车/移动端菜单)
│   │   └── Footer.tsx          # 页脚 (链接/支付图标/社交)
│   ├── home/
│   │   ├── Hero.tsx            # 首屏 Hero
│   │   ├── CategoryGrid.tsx    # 四大入口
│   │   ├── BestSellers.tsx     # 畅销产品
│   │   ├── BrandStory.tsx      # 品牌故事
│   │   └── Newsletter.tsx      # 邮件订阅
│   ├── product/
│   │   └── ProductCard.tsx     # 产品卡片
│   └── cart/
│       └── CartDrawer.tsx      # 购物车侧边抽屉
├── lib/
│   ├── types.ts                # TypeScript 类型定义
│   ├── data.ts                 # 数据导出 (categories + products)
│   ├── scraped_products.json   # 121个产品JSON (真实图片路径)
│   ├── utils.ts                # 工具函数
│   ├── api/
│   │   └── client.ts           # API客户端 (后端接口预留)
│   └── context/
│       ├── CartContext.tsx     # 购物车状态 (localStorage)
│       └── AuthContext.tsx     # 用户状态 (localStorage)
└── public/
    └── images/
        └── products/           # 289张真实产品图片
```

## 产品数据

- **总计**: 121个产品
- **图片**: 289张真实本地图片 (Bing Image Search抓取)
- **每分类**: ≥20个产品
  - maintenance-kits: 20
  - sharpening-tools: 20
  - storage-organization: 21
  - display-collection: 20
  - cleaning-tools: 20
  - edc-lifestyle: 20
- **Best Sellers**: p001-p005

## 后端API接口预留

前端通过 `src/lib/api/client.ts` 封装了API层。当前用localStorage mock，接入后端时：

1. 设置环境变量 `NEXT_PUBLIC_API_URL` 指向后端
2. 前端service层自动切换到真实API

### API端点设计

```
POST   /api/auth/login          → { user, token }
POST   /api/auth/register       → { user, token }
GET    /api/user/profile        → { user }
PUT    /api/user/profile        → { user }
GET    /api/products            → { products, total, page, totalPages }
GET    /api/products/:id        → { product }
GET    /api/products/slug/:slug → { product }
GET    /api/categories          → { categories }
GET    /api/cart                → { items }
POST   /api/cart                → { items }
PUT    /api/cart                → { items }
DELETE /api/cart/:productId     → { items }
POST   /api/checkout            → { order }
GET    /api/orders              → { orders }
```

## 政策合规

- 退换货: 7天（非30天）
- 隐私: CCPA + CPA 合规
- 管辖法: 科罗拉多州
- 支付审核定位: Hobby Accessories / Tool Maintenance Supplies / Collector Organization Products
- 禁止: Weapons / Tactical Gear / Self Defense 描述

## 支付方式（图标显示）

- Visa
- Mastercard
- American Express
- PayPal
- Apple Pay

## 已知限制

1. **SWC兼容性**: 当前环境 `@next/swc-win32-x64-msvc` 不兼容，必须用 `--webpack` 标志
2. **图片使用 `<img>` 标签**: 未使用 Next.js `<Image>` 组件（避免配置复杂性），如需优化可替换
3. **搜索功能**: Header搜索跳转到 `/shop?q=`，但Shop页未读取URL query参数（需后续补接）
4. **博客内容**: Learn页只有2篇文章有完整内容，其余6篇点击后404
5. **产品变体图片**: 变体切换不切换产品图片（仅改价格）
6. **无后端**: 所有功能前端mock，localStorage持久化

## 脚本工具

| 脚本 | 用途 |
|---|---|
| `scripts/validate.py` | 验证产品数据完整性 |
| `scripts/finalize_products.py` | 清理无图片产品 + 重新编号 |
| `scripts/incremental_scraper.py` | 增量抓取Bing图片 |
| `scripts/topup_scraper.py` | 补充不足20个的分类 |
| `scripts/generate_products.py` | 生成产品JSON模板 |
