# 项目备份与后续维护

GitHub 私有仓库：https://github.com/samsusan936602-pixel/web24
源码分支：master
备份日期：2026-10-12（Asia/Shanghai）

## 通过 GitHub 修改
重新克隆仓库后安装依赖，修改、验证、提交并推送，再按服务器的发布流程部署。

```powershell
git clone https://github.com/samsusan936602-pixel/web24.git
cd web24
npm install
node node_modules/next/dist/bin/next dev --webpack
node node_modules/next/dist/bin/next build --webpack
```

## 服务器部署信息（来自现有配置）
- 域名：jamcrestllc.com / www.jamcrestllc.com
- 应用目录：/var/www/jamcrestllc/current
- systemd 服务配置：deploy/jamcrestllc.service
- 服务用户/组：jamcrest
- Node 入口：server.js；端口：3003；监听：127.0.0.1
- Nginx 配置：deploy/nginx-jamcrestllc.conf
- TLS 文件位于服务器 /etc/letsencrypt/live/jamcrestllc.com/

本次只备份本地项目，未连接或修改服务器。服务器 IP、SSH 用户及对应私钥尚未确认，不能据此认定服务器包含完整源码。若服务器仅有 Next.js standalone 构建产物，请从 GitHub 获取源码修改并重新发布。若直接在服务器修改源码，应将改动同步回 GitHub；修改前先备份服务器文件。

## 本地凭据
用户目录 C:\Users\app\.ssh 中的密钥及 known_hosts 保留原位。GitHub 登录由系统凭据管理器保存。没有将私钥或登录令牌写入仓库。本地项目目录中未发现 .env 或私钥文件。

## 备份内容
源码、产品数据、图片、文档、测试、脚本及部署配置保存于仓库；既有部署压缩包和界面检查资料保存于对应 GitHub Release 附件。node_modules、.next 等可再生成文件及调试日志不作为源码备份。
