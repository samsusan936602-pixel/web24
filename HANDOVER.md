# EdgeCraft E-Commerce 站点 — 交接文档

## 项目概述

**项目路径**: `E:\web\web24`
**品牌**: EdgeCraft — Preserve What You Carry
**定位**: Premium Tools & Organization For Knife Collectors And EDC Enthusiasts
**公司**: 美国科罗拉多州 Denver
**技术栈**: Next.js 16.2.11 (App Router) + React 19 + Tailwind CSS v4 + Framer Motion + react-icons
**构建命令**: `node node_modules/next/dist/bin/next build --webpack`（SWC不兼容，必须用webpack模式）
**Dev命令**: `node node_modules/next/dist/bin/next dev --webpack`
**验证数据**: `python scripts/validate.py`

---

## 1. 当前状态

### 1.1 产品数据（120个产品，6分类各20个）

| 分类 | 产品来源 | 数量 |
|---|---|---|
| maintenance-kits | OtterWax（保养蜡/油/护理套装） | 20 |
| sharpening-tools | SharpeningSupplies（磨刀石/陶瓷棒） | 20 |
| storage-organization | DangoProducts(10) + BucketBoss/Ridge(10) | 20 |
| display-collection | DangoProducts(6) + Ridge/BucketBoss(14) | 20 |
| cleaning-tools | OtterWax+KPL（清洁刷/布/套装） | 20 |
| edc-lifestyle | DangoProducts(16) + BucketBoss/Ridge(4) | 20 |

- 图片全部本地化在 `public/images/products/`（120张）
- 0外部URL，0SVG占位图
- 价格区间：$10-$199
- 每个产品都有变体选项

### 1.2 页面清单（22路由）

| 路由 | 状态 | 说明 |
|---|---|---|
| `/` | ✅ | Hero+分类网格+畅销+品牌故事+订阅 |
| `/shop` | ✅ | 搜索/筛选/排序/分页(24/页) |
| `/shop/[category]` | ✅ | 分类页 |
| `/shop/[category]/[slug]` | ✅ | 产品详情（变体/规格/相关推荐/JSON-LD） |
| `/bundles` | ✅ | 3个套装，促销码 `EDGE10` 享9折 |
| `/learn` | ✅ | 6篇博客列表 |
| `/learn/[slug]` | ✅ | 6篇完整文章 |
| `/about` | ✅ | 品牌故事 |
| `/faq` | ✅ | 5类20问 |
| `/cart` | ✅ | 购物车 |
| `/checkout` | ✅ | 三步骤+促销码 |
| `/login` | ✅ | 登录 |
| `/register` | ✅ | 注册 |
| `/account` | ✅ | 用户中心 |
| `/policies/returns` | ✅ | 7天退换货 |
| `/policies/privacy` | ✅ | CCPA+CPA+GDPR |
| `/policies/terms` | ✅ | 科州法 |
| `/policies/shipping` | ✅ | 运输政策 |
| `/policies/warranty` | ✅ | 1年+2年延保 |
| `/sitemap.xml` | ✅ | 动态站点地图 |
| `/robots.txt` | ✅ | 爬虫规则 |

### 1.3 合规状态

| 合规项 | 状态 |
|---|---|
| Cookie同意横幅 | ✅ `CookieConsent` 组件 |
| "Do Not Sell" 链接 | ✅ Footer 法律链接区 |
| CCPA/CPA 隐私政策 | ✅ 完整 |
| GDPR 国际用户条款 | ✅ 隐私政策含 GDPR 章节 |
| 政策页电话/地址 | ✅ (303) 555-0142, PO Box 18207, Denver CO 80218 |
| og:image + Twitter Card | ✅ layout.tsx |
| Product JSON-LD | ✅ 产品详情页 |
| 品牌合规 | ✅ 无武器/战术/自卫描述 |
| 支付方式图标 | ✅ Visa/Mastercard/Amex/PayPal/Apple Pay |
| 促销码 | ✅ 结账页 `EDGE10` 9折 |

### 1.4 图片资产

| 用途 | 数量 | 路径 |
|---|---|---|
| 产品图 | 120张 | `public/images/products/p001-1.jpg` ~ `p120-1.jpg` |
| Hero背景 | 1张 | `public/images/hero-bg.jpg`（Unsplash皮革工作台 245KB） |
| 分类卡片图 | 6张 | `public/images/cat-*.jpg` |
| 分类数据图 | 6张 | `public/images/categories/*.jpg` |
| 品牌故事 | 1张 | `public/images/brand-story.jpg` |
| About背景 | 1张 | `public/images/about-hero.jpg` |
| 套装图 | 3张 | `public/images/bundle-*.jpg` |
| 博客配图 | 6张 | `public/images/blog/blog-*.jpg` |

### 1.5 配色系统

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

---

## 2. 文件结构

```
src/
├── app/
│   ├── layout.tsx              # 根布局（字体+Provider+CookieConsent）
│   ├── page.tsx                # 首页
│   ├── globals.css             # 全局样式+Tailwind主题
│   ├── sitemap.ts              # 站点地图
│   ├── robots.ts               # 爬虫规则
│   ├── shop/
│   │   ├── page.tsx            # 全部商品
│   │   └── [category]/
│   │       ├── page.tsx        # 分类页
│   │       ├── layout.tsx      # 分类metadata
│   │       └── [slug]/
│   │           ├── page.tsx    # 产品详情
│   │           └── layout.tsx  # 产品metadata
│   ├── bundles/page.tsx        # 套装页
│   ├── learn/
│   │   ├── page.tsx            # 博客列表
│   │   └── [slug]/
│   │       ├── page.tsx        # 博客文章
│   │       └── layout.tsx      # 文章metadata
│   ├── about/page.tsx          # 关于
│   ├── faq/
│   │   ├── page.tsx            # FAQ
│   │   └── layout.tsx          # FAQ metadata
│   ├── login/page.tsx          # 登录
│   ├── register/page.tsx       # 注册
│   ├── cart/page.tsx           # 购物车
│   ├── checkout/page.tsx       # 结账（三步骤+促销码）
│   ├── account/page.tsx        # 用户中心
│   └── policies/
│       ├── returns/page.tsx
│       ├── privacy/page.tsx
│       ├── terms/page.tsx
│       ├── shipping/page.tsx
│       └── warranty/page.tsx
├── components/
│   ├── layout/
│   │   ├── Header.tsx          # 导航栏
│   │   ├── Footer.tsx          # 页脚（含法律链接）
│   │   └── CookieConsent.tsx   # Cookie同意横幅
│   ├── home/
│   │   ├── Hero.tsx
│   │   ├── CategoryGrid.tsx    # 6分类入口
│   │   ├── BestSellers.tsx
│   │   ├── BrandStory.tsx
│   │   └── Newsletter.tsx
│   ├── product/
│   │   └── ProductCard.tsx     # 产品卡片（等高对齐）
│   └── cart/
│       └── CartDrawer.tsx      # 购物车抽屉
├── lib/
│   ├── types.ts                # TypeScript类型
│   ├── data.ts                 # 数据导出（productCount动态计算）
│   ├── scraped_products.json   # 120个产品JSON
│   ├── utils.ts                # 工具函数
│   ├── api/client.ts           # API客户端（后端预留）
│   └── context/
│       ├── CartContext.tsx     # 购物车状态
│       └── AuthContext.tsx     # 用户状态
└── public/
    └── images/
        ├── products/           # 120张产品图
        ├── categories/         # 6张分类图
        ├── blog/               # 6张博客图
        ├── hero-bg.jpg
        ├── about-hero.jpg
        ├── brand-story.jpg
        ├── cat-*.jpg (6张)
        └── bundle-*.jpg (3张)
```

---

## 3. 可用 Shopify 数据源（17个站点）

以下站点 `/products.json` API 可用（无反爬）：

| 站点 | URL | 产品类型 |
|---|---|---|
| DangoProducts | dangoproducts.com | EDC钱包/托盘/配件 |
| QuietCarry | quietcarry.com | EDC刀具（注意品牌禁令） |
| BigIDesign | bigidesign.com | EDC笔/工具 |
| SharpeningSupplies | sharpeningsupplies.com | 磨刀石/磨刀器 |
| SpringfieldLeather | springfieldleather.com | 皮革保养/工具 |
| OtterWax | otterwax.com | 保养蜡/护理套装/刷子 |
| KnifePivotLube | knifepivotlube.com | 刀具润滑油/清洁 |
| BucketBoss | bucketboss.com | 工具袋/工具带 |
| ChemicalGuys | chemicalguys.com | 清洁用品（需过滤汽车产品） |
| Ridge | ridge.com | 钱包/配件 |
| Ekster | ekster.com | 钱包/配件 |
| OrbitGear | orbitgear.net | 包袋（需过滤服装） |
| CountyComm | countycomm.com | EDC配件 |
| GoingGear | goinggear.com | EDC/户外配件 |
| DistilUnion | distilunion.com | EDC配件 |
| Wandrd | wandrd.com | 收纳/展示 |
| Maxpedition | maxpedition.com | 包袋/收纳 |

**注意**: 部分站点有429速率限制，需间隔2秒以上。

---

## 4. 脚本工具

| 脚本 | 用途 |
|---|---|
| `scripts/validate.py` | 验证产品数据完整性 |
| `scripts/fix_category_imgs.py` | 更新分类图片匹配 |
| `scripts/fix_prices.py` | 价格封顶修复 |
| `scripts/fix_ids.py` | 产品ID重新编号 |
| `scripts/fix_image_ids.py` | 图片文件名同步产品ID |
| `scripts/check_images.py` | 检查所有图片状态 |
| `scripts/shopify_scraper_v3.py` | Shopify产品抓取（17个站点） |
| `scripts/fix_all.py` | 综合修复（过滤+清洗+变体+价格） |
| `scripts/fix_categories.py` | 分类修复 |
| `scripts/fix_final.py` | 最终修复（EdgeCraft品牌产品生成） |
| `scripts/fix_ec_images_v3.py` | EC产品图片匹配修复 |
| `scripts/restore_ec_names.py` | 恢复EC产品名称 |

---

## 5. 品牌合规要求

- **禁止**: Weapons / Tactical Gear / Self Defense 描述
- **支付审核定位**: Hobby Accessories / Tool Maintenance Supplies / Collector Organization Products
- **退换货**: 7天（非30天）
- **管辖法**: 科罗拉多州
- **隐私**: CCPA + CPA 合规
- **保修**: 1年标准 + 2年延保（高端系列）
- **支付方式**: Visa, Mastercard, American Express, PayPal, Apple Pay
- **公司地址**: Denver, Colorado, USA
- **联系邮箱**: support@edgecraft.com, privacy@edgecraft.com, warranty@edgecraft.com
- **电话**: (303) 555-0142（占位符，需替换为真实号码）

---

## 6. 已知限制

1. **SWC兼容性**: 当前环境 `@next/swc-win32-x64-msvc` 不兼容，必须用 `--webpack` 标志
2. **无后端**: 所有功能前端mock，localStorage持久化
3. **产品只有1张图**: 所有120个产品都只有1张图片，详情页缩略图切换UI不会触发
4. **EdgeCraft品牌产品**: 部分产品图片来自其他Shopify产品，可能与产品名称不完全匹配
5. **税率硬编码7%**: 结账页税率固定7%，实际应按地址计算
6. **密码无强度指示**: 注册页无密码强度提示
7. **无CAPTCHA**: 登录/注册/结账无验证码
8. **localStorage存敏感数据**: AuthContext用localStorage存用户信息

---

## 7. 后续工作建议

### P0 — 部署前必须
1. **公司资料填写**: 替换 (303) 555-0142 为真实电话，PO Box 18207 为真实地址
2. **域名配置**: 将 `edgecraft.com` 替换为真实域名（layout.tsx, sitemap.ts, robots.ts）
3. **后端对接**: 设置 `NEXT_PUBLIC_API