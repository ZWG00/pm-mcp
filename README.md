# PM Demo MCP

一个基于 FastMCP 的最小 MCP Server（Streamable HTTP），用于在 AI 中台测试 MCP 接入。

## 工具

- `make_prd_outline(topic)`：根据主题生成 PRD 大纲

## 本地运行

```bash
pip install -r requirements.txt
python server.py
# 端点: http://127.0.0.1:8000/mcp
```

检查工具是否注册：

```bash
fastmcp inspect server.py:mcp
```

## 免费部署（Prefect Horizon）

1. 用 GitHub 登录 Prefect Horizon（FastMCP Cloud）
2. 点 **Deploy Server**，选择本仓库 `pm-mcp`
3. 部署完成后得到公网地址：`https://pm-mcp-xxxx.fastmcp.app/mcp`

## 在公司 AI 中台填写

| 字段 | 值 |
|---|---|
| 工具类型 | MCP |
| 协议类型 | Streamable |
| 授权方式 | 测试可先选「无需授权」，正式用改 OAuth2.0 或加 Header `Authorization: Bearer <token>` |
| URL | `https://pm-mcp-xxxx.fastmcp.app/mcp`（或内网部署的 `http://<IP>:8000/mcp`） |

## 测试 prompt

> 帮我用 `make_prd_outline` 生成「团队 OKR 看板」的 PRD 大纲

> 注意：此示例仅用于打通链路；生产环境请为 HTTP 端点配置鉴权，不要裸奔公网。
