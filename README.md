# X-Claw 个人助理Agent系统

> 一个功能强大的个人助理Agent系统，支持多Agent协同、RAG检索、Skill执行、沙箱代码执行等高级功能。

## 🌟 核心功能

- ✅ **RAG支持**：支持PDF、Markdown、聊天记录等文档的检索增强生成
- ✅ **多Agent协同**：层级式Agent架构，主Agent调度子Agent协作完成任务
- ✅ **Skill执行**：预置Skill + 用户自定义Skill，支持Skill Hub管理
- ✅ **记忆存储**：短期记忆（可配置轮数）+ 长期记忆（用户偏好、历史任务）
- ✅ **沙箱执行**：基于Daytona的安全沙箱，支持代码执行、文件操作、网络请求
- ✅ **第三方集成**：优先支持飞书，后续扩展钉钉、微信等
- ✅ **Web聊天界面**：现代化的Web界面，支持文本、图片等消息类型
- ✅ **CLI模式**：命令行交互模式，支持Token认证
- ✅ **大模型支持**：用户级别的大模型配置，支持多种主流大模型
- ✅ **多租户支持**：支持多团队、多用户，团队间资源隔离

## 🏗️ 技术架构

### 后端技术栈
- **Web框架**: FastAPI
- **AI框架**: LangChain + LangGraph (DeepAgents)
- **数据库**: MySQL 8.0+ + Redis 7.0+ + Milvus 2.3+ + Elasticsearch 8.0+
- **任务队列**: Celery
- **ORM**: SQLAlchemy + Alembic
- **沙箱**: Daytona
- **日志**: Loguru

### 前端技术栈
- **框架**: React 18 + TypeScript
- **构建工具**: Vite 5+
- **UI库**: Ant Design 5+
- **状态管理**: Zustand
- **HTTP客户端**: Axios

## 📁 项目结构

```
x-claw/
├── backend/                 # 后端服务
│   ├── app/
│   │   ├── api/            # API路由
│   │   ├── core/           # 核心配置
│   │   ├── models/         # 数据模型
│   │   ├── schemas/        # Pydantic模式
│   │   ├── services/       # 业务逻辑
│   │   ├── agents/         # Agent相关
│   │   ├── skills/         # Skill相关
│   │   ├── rag/            # RAG相关
│   │   ├── memory/         # 记忆相关
│   │   ├── sandbox/        # 沙箱相关
│   │   ├── integrations/   # 第三方集成
│   │   └── utils/          # 工具函数
│   ├── tests/              # 测试
│   └── scripts/            # 脚本
├── frontend/               # 前端应用
│   ├── src/
│   │   ├── components/     # 组件
│   │   ├── pages/          # 页面
│   │   ├── services/       # API服务
│   │   ├── store/          # 状态管理
│   │   ├── hooks/          # 自定义Hooks
│   │   ├── utils/          # 工具函数
│   │   └── types/          # TypeScript类型
│   └── public/             # 静态资源
├── cli/                    # CLI客户端
├── skills/                 # 预置Skill
├── docs/                   # 文档
├── docker/                 # Docker配置
└── deploy/                 # 部署脚本
```

## 🚀 快速开始

### 🎯 一键启动（推荐）

我们提供了自动化脚本来快速设置和启动系统：

```bash
# 1. 环境设置（首次使用）
./setup.sh

# 2. 启动服务
./start.sh

# 3. 在新终端启动前端
cd frontend && npm run dev
```

详细说明请查看：[最小化测试指南](docs/minimal-test-guide.md)

### 📋 环境要求

- **Conda**: Miniconda或Anaconda（用于Python环境管理）
- **Docker**: 用于运行外部服务（MySQL、Redis、Daytona等）
- **Node.js**: 18+版本

### 🔧 手动安装步骤

如果需要手动安装，请按以下步骤操作：

#### 1. 克隆项目

```bash
git clone https://github.com/x43125/x-claw.git
cd x-claw
```

#### 2. 创建Conda环境

```bash
# 创建并激活环境
conda create -n x-claw python=3.10 -y
conda activate x-claw
```

#### 3. 启动Docker服务

```bash
# 启动最小化Docker服务（MySQL、Redis、Daytona）
docker-compose -f docker-compose.minimal.yml up -d

# 或启动完整服务栈
docker-compose up -d
```

#### 4. 配置环境变量

```bash
cd backend
cp .env.example .env
# 编辑.env文件配置必要参数
```

#### 5. 安装后端依赖

```bash
cd backend
pip install -r requirements.txt
alembic upgrade head
```

#### 6. 启动后端服务

```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

#### 7. 安装前端依赖

```bash
cd frontend
npm install
```

#### 8. 启动前端服务

```bash
cd frontend
npm run dev
```

#### 9. 访问应用

- 前端界面: http://localhost:3000
- API文档: http://localhost:8000/docs
- 健康检查: http://localhost:8000/api/v1/health

### 🐳 Docker服务说明

系统使用Docker运行以下外部服务：

#### 最小化配置（docker-compose.minimal.yml）
- **MySQL 8.0**: 主数据库
- **Redis 7.0**: 缓存和会话存储

#### 完整配置（docker-compose.yml）
- 所有最小化配置服务
- **Milvus 2.3**: 向量数据库（RAG功能）
- **Elasticsearch 8.0**: 搜索引擎
- **Prometheus + Grafana**: 监控系统

#### Daytona沙箱（可选）
Daytona是开发环境管理工具，用于沙箱代码执行功能。需要在宿主机单独安装：

```bash
# 安装Daytona
curl -fsSL https://download.daytona.io/daytona/install.sh | bash

# 启动Daytona服务
daytona server

# 详细配置请参考：https://docs.daytona.io/
```

## 📚 文档

详细的设计文档请查看 [docs/design.md](docs/design.md)

### 主要章节

1. [项目概述](docs/design.md#1-项目概述)
2. [技术选型](docs/design.md#2-技术选型)
3. [系统架构设计](docs/design.md#3-系统架构设计)
4. [数据库设计](docs/design.md#4-数据库设计)
5. [API接口设计](docs/design.md#5-api接口设计)
6. [核心功能设计](docs/design.md#6-核心功能设计)
7. [前端设计](docs/design.md#7-前端设计)
8. [集成方案](docs/design.md#8-集成方案)
9. [安全设计](docs/design.md#9-安全设计)
10. [运维方案](docs/design.md#10-运维方案)
11. [开发规范](docs/design.md#11-开发规范)
12. [第一期开发计划](docs/design.md#12-第一期开发计划)

## 🔧 开发指南

### 后端开发

```bash
cd backend

# 运行测试
pytest

# 代码格式化
black app/
isort app/

# 类型检查
mypy app/
```

### 前端开发

```bash
cd frontend

# 运行测试
npm test

# 代码格式化
npm run lint
npm run format

# 类型检查
npm run type-check
```

## 🐳 Docker部署

### 使用Docker Compose

```bash
# 启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

## 📈 开发计划

### 第一期（MVP）- 2-3个月
- ✅ 用户系统（注册、登录、基础权限）
- ✅ 单Agent基础对话
- ✅ 记忆存储基础功能
- ✅ Web聊天界面
- ✅ CLI模式基本聊天
- ✅ 大模型配置
- ✅ 预置Skill（天气、代码Review、PDF、Word处理）
- ✅ 沙箱执行基础功能
- ✅ 基础日志系统
- ✅ 飞书集成（文本消息收发）

### 第二期（增强版）- 1-2个月
- ⏳ 多Agent层级协同
- ⏳ RAG完整功能
- ⏳ 用户自定义Skill与上传
- ⏳ Skill Hub基础版
- ⏳ 图片消息支持
- ⏳ 多团队支持
- ⏳ 权限细化（RBAC）
- ⏳ 敏感操作确认机制
- ⏳ 监控告警系统
- ⏳ 配置管理界面

### 第三期（完善版）- 1-2个月
- ⏳ 钉钉集成
- ⏳ 微信集成
- ⏳ Skill Hub增强
- ⏳ 成本优化
- ⏳ 高可用部署
- ⏳ 高级权限管理
- ⏳ 数据分析仪表盘
- ⏳ Agent性能优化
- ⏳ 更多预置Skill
- ⏳ 插件系统

## 🤝 贡献指南

我们欢迎所有形式的贡献！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'feat: add some amazing feature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

请阅读 [开发规范](docs/design.md#11-开发规范) 了解更多信息。

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 🙏 致谢

- [LangChain](https://github.com/langchain-ai/langchain) - 强大的LLM应用开发框架
- [FastAPI](https://github.com/tiangolo/fastapi) - 现代化的Python Web框架
- [React](https://github.com/facebook/react) - 用于构建用户界面的JavaScript库
- [Daytona](https://github.com/daytonaio/daytona) - 开发环境管理工具

## 📮 联系方式

- 项目地址: https://github.com/your-username/x-claw
- 问题反馈: [GitHub Issues](https://github.com/your-username/x-claw/issues)
- 技术讨论: [GitHub Discussions](https://github.com/your-username/x-claw/discussions)

## ⭐ Star History

如果这个项目对你有帮助，请给我们一个 ⭐️

---

**注意**: 本项目目前处于开发阶段，API可能会有变动。建议在生产环境使用前进行充分测试。