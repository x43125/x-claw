# X-Claw 个人助理Agent系统 - 详细设计文档

## 📋 目录

1. [项目概述](#1-项目概述)
2. [技术选型](#2-技术选型)
3. [系统架构设计](#3-系统架构设计)
4. [数据库设计](#4-数据库设计)
5. [API接口设计](#5-api接口设计)
6. [核心功能设计](#6-核心功能设计)
7. [前端设计](#7-前端设计)
8. [集成方案](#8-集成方案)
9. [安全设计](#9-安全设计)
10. [运维方案](#10-运维方案)
11. [开发规范](#11-开发规范)
12. [第一期开发计划](#12-第一期开发计划)

---

## 1. 项目概述

### 1.1 项目背景

X-Claw是一个功能强大的个人助理Agent系统，旨在通过AI大模型技术为用户提供智能化的个人助理服务。系统支持多Agent协同、RAG检索、Skill执行、沙箱代码执行等高级功能，并可以与飞书、钉钉、微信等第三方平台集成。

### 1.2 核心功能

1. **RAG支持**：支持PDF、Markdown、聊天记录等文档的检索增强生成
2. **多Agent协同**：层级式Agent架构，主Agent调度子Agent协作完成任务
3. **Skill执行**：预置Skill + 用户自定义Skill，支持Skill Hub管理
4. **记忆存储**：短期记忆（可配置轮数）+ 长期记忆（用户偏好、历史任务）
5. **沙箱执行**：基于Daytona的安全沙箱，支持代码执行、文件操作、网络请求
6. **第三方集成**：优先支持飞书，后续扩展钉钉、微信等
7. **Web聊天界面**：现代化的Web界面，支持文本、图片等消息类型
8. **CLI模式**：命令行交互模式，支持Token认证
9. **大模型支持**：用户级别的大模型配置，支持多种主流大模型
10. **多租户支持**：支持多团队、多用户，团队间资源隔离

### 1.3 开发阶段规划

#### 第一期（MVP - 2-3个月）
- 用户系统（注册、登录、基础权限）
- 单Agent基础对话
- 记忆存储基础功能
- Web聊天界面
- CLI模式基本聊天
- 大模型配置
- 预置Skill（天气、代码Review、PDF、Word处理）
- 沙箱执行基础功能
- 基础日志系统
- 飞书集成（文本消息收发）

#### 第二期（增强版 - 1-2个月）
- 多Agent层级协同
- RAG完整功能
- 用户自定义Skill与上传
- Skill Hub基础版
- 图片消息支持
- 多团队支持
- 权限细化（RBAC）
- 敏感操作确认机制
- 监控告警系统
- 配置管理界面

#### 第三期（完善版 - 1-2个月）
- 钉钉集成
- 微信集成
- Skill Hub增强
- 成本优化
- 高可用部署
- 高级权限管理
- 数据分析仪表盘
- Agent性能优化
- 更多预置Skill
- 插件系统

---

## 2. 技术选型

### 2.1 后端技术栈

| 组件 | 选型 | 说明 |
|------|------|------|
| Web框架 | FastAPI | 高性能异步框架，自动生成API文档 |
| AI框架 | LangChain + LangGraph | DeepAgents支持，成熟的Agent开发框架 |
| 主数据库 | MySQL 8.0+ | 稳定可靠的关系型数据库 |
| 缓存/队列 | Redis 7.0+ | 高性能缓存、会话存储、Celery消息队列 |
| 向量数据库 | Milvus 2.3+ | 开源向量数据库，支持高性能向量检索 |
| 搜索引擎 | Elasticsearch 8.0+ | 关键词检索，与Milvus混合检索 |
| 任务队列 | Celery | 异步任务处理 |
| ORM | SQLAlchemy + Alembic | Python主流ORM，支持数据库迁移 |
| 沙箱 | Daytona | 快速启动的代码执行沙箱 |
| 日志 | Loguru | 结构化日志，易于查询和分析 |
| 监控 | Prometheus + Grafana | 基础监控和可视化 |
| API文档 | FastAPI自动生成 | OpenAPI/Swagger规范 |

### 2.2 前端技术栈

| 组件 | 选型 | 说明 |
|------|------|------|
| 框架 | React 18 | 成熟的前端框架 |
| 语言 | TypeScript 5+ | 类型安全 |
| 构建工具 | Vite 5+ | 快速的开发构建工具 |
| UI库 | Ant Design 5+ | 企业级UI组件库 |
| 状态管理 | Zustand | 轻量级状态管理 |
| HTTP客户端 | Axios | 流行的HTTP客户端 |
| 实时通信 | WebSocket API | 浏览器原生支持 |
| 路由 | React Router 6+ | React官方路由库 |
| 代码规范 | ESLint + Prettier | 代码质量保证 |

### 2.3 DevOps技术栈

| 组件 | 选型 | 说明 |
|------|------|------|
| 容器化 | Docker + Docker Compose | 本地开发和部署 |
| 版本控制 | Git + GitHub | 代码管理和CI/CD |
| CI/CD | GitHub Actions | 自动化构建和部署 |
| 反向代理 | Nginx | Web服务器和反向代理 |

### 2.4 第三方服务集成

| 服务 | 集成方式 | 说明 |
|------|----------|------|
| 大模型 | LangChain统一接口 | 支持OpenAI、Anthropic、通义千问、文心一言等 |
| 飞书 | Webhook API | 企业自建应用，消息收发 |
| 钉钉 | Webhook API | 后期集成 |
| 微信 | 公众号API | 后期集成 |

---

## 3. 系统架构设计

### 3.1 整体架构图

```
┌─────────────────────────────────────────────────────────────────┐
│                           客户端层                                │
├──────────────────────┬──────────────────────┬─────────────────────┤
│   Web前端 (React)    │   CLI客户端          │   第三方平台         │
│   - 聊天界面         │   - 命令行交互       │   - 飞书             │
│   - 配置管理         │   - Token认证        │   - 钉钉(后期)       │
│   - Agent管理        │                      │   - 微信(后期)       │
└──────────┬───────────┴──────────┬───────────┴──────────┬──────────┘
           │                      │                      │
           │ HTTPS/WebSocket      │ HTTPS/Token          │ Webhook
           ▼                      ▼                      ▼
┌─────────────────────────────────────────────────────────────────┐
│                          网关层                                  │
│                   Nginx (反向代理 + SSL)                         │
└─────────────────────────────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────────────────────────────┐
│                        应用层 (FastAPI)                          │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ 认证授权模块  │  │ 用户管理模块  │  │ 团队管理模块  │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ Agent管理模块 │  │ 对话管理模块  │  │ Skill管理模块 │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ RAG管理模块   │  │ 记忆管理模块  │  │ 配置管理模块  │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ 飞书集成模块  │  │ 沙箱管理模块  │  │ 日志监控模块  │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└─────────────────────────────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────────────────────────────┐
│                         核心层                                   │
├─────────────────────────────────────────────────────────────────┤
│  ┌──────────────────────┐  ┌──────────────────────┐          │
│  │   Agent编排引擎      │  │   记忆管理系统       │          │
│  │   - LangGraph        │  │   - 短期记忆         │          │
│  │   - 多Agent协同      │  │   - 长期记忆         │          │
│  │   - 任务调度         │  │   - 记忆检索         │          │
│  └──────────────────────┘  └──────────────────────┘          │
│  ┌──────────────────────┐  ┌──────────────────────┐          │
│  │   Skill执行引擎      │  │   RAG检索系统        │          │
│  │   - Skill加载        │  │   - 文档解析         │          │
│  │   - 权限控制         │  │   - 向量检索         │          │
│  │   - 敏感操作确认     │  │   - 混合检索         │          │
│  └──────────────────────┘  └──────────────────────┘          │
│  ┌──────────────────────┐  ┌──────────────────────┐          │
│  │   沙箱管理系统       │  │   大模型适配器       │          │
│  │   - Daytona集成      │  │   - LangChain统一接口 │          │
│  │   - 环境管理         │  │   - 模型切换         │          │
│  │   - 资源限制         │  │   - 成本追踪         │          │
│  └──────────────────────┘  └──────────────────────┘          │
└─────────────────────────────────────────────────────────────────┘
           │                    │                    │
           ▼                    ▼                    ▼
┌───────────────────┐  ┌───────────────────┐  ┌───────────────────┐
│    MySQL          │  │    Redis          │  │   Milvus          │
│    - 用户数据      │  │    - 缓存         │  │   - 向量数据      │
│    - 对话历史      │  │    - 会话         │  │   - RAG索引       │
│    - 记忆数据      │  │    - 队列         │  └───────────────────┘
│    - 配置数据      │  └───────────────────┘
│    - Skill元数据   │
└───────────────────┘
           │
           ▼
┌───────────────────┐
│  Elasticsearch    │
│  - 关键词检索      │
│  - 文档索引        │
└───────────────────┘

           │
           ▼
┌─────────────────────────────────────────────────────────────────┐
│                        外部服务                                  │
│  - 大模型API (OpenAI, Anthropic, 通义千问, 文心一言等)            │
│  - 飞书API                                                        │
│  - Daytona服务                                                   │
│  - Skill Hub (官方)                                              │
└─────────────────────────────────────────────────────────────────┘
```

### 3.2 模块划分

#### 3.2.1 用户与权限模块
- 用户注册/登录
- JWT Token管理
- 角色权限管理（admin/普通用户）
- 多团队管理
- 团队成员管理

#### 3.2.2 Agent管理模块
- Agent创建/编辑/删除
- Agent配置（模型、温度、提示词等）
- 多Agent层级管理
- Agent状态监控

#### 3.2.3 对话管理模块
- 会话创建/管理
- 消息收发
- 上下文管理（短期记忆）
- 流式响应
- 多端同步

#### 3.2.4 Skill管理模块
- 预置Skill管理
- 用户自定义Skill
- Skill Hub集成
- Skill上传/下载
- Skill权限控制

#### 3.2.5 RAG管理模块
- 文档上传/解析
- 向量索引管理
- 混合检索（向量+关键词）
- 文档管理

#### 3.2.6 记忆管理模块
- 长期记忆存储
- 记忆检索
- 记忆总结
- 记忆过期清理

#### 3.2.7 沙箱管理模块
- Daytona集成
- 沙箱环境管理
- 代码执行
- 文件操作
- 网络请求
- 敏感操作确认

#### 3.2.8 配置管理模块
- 大模型配置
- 系统参数配置
- 用户偏好设置
- 配置版本管理

#### 3.2.9 飞书集成模块
- Webhook消息接收
- 消息发送
- 用户绑定
- 消息类型适配

#### 3.2.10 日志监控模块
- 操作日志记录
- 错误日志
- 性能监控
- 告警规则

### 3.3 技术架构

#### 3.3.1 分层架构
```
表示层 (Presentation Layer)
    ├── Web前端
    ├── CLI客户端
    └── 第三方集成

应用层 (Application Layer)
    ├── FastAPI路由
    ├── 业务逻辑
    └── 数据验证

领域层 (Domain Layer)
    ├── Agent编排引擎
    ├── Skill执行引擎
    ├── 记忆管理系统
    ├── RAG检索系统
    └── 沙箱管理系统

基础设施层 (Infrastructure Layer)
    ├── 数据库访问
    ├── 缓存管理
    ├── 消息队列
    ├── 外部API调用
    └── 日志监控
```

#### 3.3.2 代码架构
```
x-claw/
├── backend/
│   ├── app/
│   │   ├── api/              # API路由
│   │   ├── core/             # 核心配置
│   │   ├── models/           # 数据模型
│   │   ├── schemas/          # Pydantic模式
│   │   ├── services/         # 业务逻辑
│   │   ├── agents/           # Agent相关
│   │   ├── skills/           # Skill相关
│   │   ├── rag/              # RAG相关
│   │   ├── memory/           # 记忆相关
│   │   ├── sandbox/          # 沙箱相关
│   │   ├── integrations/     # 第三方集成
│   │   └── utils/            # 工具函数
│   ├── tests/                # 测试
│   ├── scripts/              # 脚本
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/       # 组件
│   │   ├── pages/            # 页面
│   │   ├── services/         # API服务
│   │   ├── store/            # 状态管理
│   │   ├── hooks/            # 自定义Hooks
│   │   ├── utils/            # 工具函数
│   │   └── types/            # TypeScript类型
│   ├── public/
│   └── package.json
├── cli/                      # CLI客户端
├── skills/                   # 预置Skill
├── docs/                     # 文档
├── docker/                   # Docker配置
└── deploy/                   # 部署脚本
```

### 3.4 部署架构

#### 3.4.1 开发环境
```
本地开发机器
├── 前端开发服务器 (Vite)
├── 后端开发服务器 (FastAPI)
├── MySQL (Docker容器)
├── Redis (Docker容器)
├── Milvus (Docker容器)
├── Elasticsearch (Docker容器)
└── Celery Worker (Docker容器)
```

#### 3.4.2 生产环境（单机部署）
```
服务器
├── Nginx (反向代理 + SSL)
├── FastAPI (Uvicorn + Gunicorn)
├── MySQL (生产环境)
├── Redis (生产环境)
├── Milvus (生产环境)
├── Elasticsearch (生产环境)
├── Celery Worker (多进程)
├── Prometheus + Grafana
└── Daytona服务
```

---

## 4. 数据库设计

### 4.1 ER图

```
┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│    User     │       │    Team     │       │ Membership  │
├─────────────┤       ├─────────────┤       ├─────────────┤
│ id (PK)     │◄──────│ id (PK)     │◄──────│ user_id (FK)│
│ username    │       │ name        │       │ team_id (FK)│
│ email       │       │ description │       │ role        │
│ password    │       │ created_at  │       │ created_at  │
│ role        │       │ updated_at  │       └─────────────┘
│ created_at  │       └─────────────┘
│ updated_at  │
└─────────────┘
       │
       │
┌──────▼───────┐       ┌─────────────┐       ┌─────────────┐
│  Conversation│       │   Message   │       │  Memory     │
├──────────────┤       ├─────────────┤       ├─────────────┤
│ id (PK)      │◄──────│ id (PK)     │       │ id (PK)     │
│ user_id (FK) │       │ conv_id (FK)│       │ user_id (FK)│
│ team_id (FK) │       │ role        │       │ content     │
│ title        │       │ content     │       │ type        │
│ created_at   │       │ created_at  │       │ metadata    │
│ updated_at   │       └─────────────┘       │ created_at  │
└──────────────┘                              └─────────────┘
       │
┌──────▼───────┐       ┌─────────────┐       ┌─────────────┐
│    Agent     │       │ SkillConfig │       │  RAGDoc     │
├──────────────┤       ├─────────────┤       ├─────────────┤
│ id (PK)      │       │ id (PK)     │       │ id (PK)     │
│ user_id (FK) │       │ name        │       │ user_id (FK)│
│ team_id (FK) │       │ type        │       │ title       │
│ name         │       │ config      │       │ content     │
│ type         │       │ is_builtin  │       │ doc_type    │
│ config       │       │ created_at  │       │ created_at  │
│ parent_id    │       └─────────────┘       └─────────────┘
│ created_at   │
│ updated_at   │
└──────────────┘

┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│   UserConfig│       │   LLMConfig │       │  SandboxLog │
├─────────────┤       ├─────────────┤       ├─────────────┤
│ id (PK)     │       │ id (PK)     │       │ id (PK)     │
│ user_id (FK)│       │ user_id (FK)│       │ user_id (FK)│
│ preferences │       │ provider    │       │ command     │
│ created_at  │       │ model       │       │ output      │
│ updated_at  │       │ api_key     │       │ status      │
└─────────────┘       │ config      │       │ created_at  │
                      │ created_at  │       └─────────────┘
                      └─────────────┘

┌─────────────┐       ┌─────────────┐
│ FeishuBinding│      │  OperationLog│
├─────────────┤       ├─────────────┤
│ id (PK)     │       │ id (PK)     │
│ user_id (FK)│       │ user_id (FK)│
│ open_id     │       │ action      │
│ union_id    │       │ resource    │
│ app_id      │       │ details     │
│ created_at  │       │ ip_address  │
└─────────────┘       │ created_at  │
                      └─────────────┘
```

### 4.2 表结构设计

#### 4.2.1 用户表 (users)
```sql
CREATE TABLE users (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL COMMENT '用户名',
    email VARCHAR(100) UNIQUE NOT NULL COMMENT '邮箱',
    password_hash VARCHAR(255) NOT NULL COMMENT '密码哈希',
    role ENUM('admin', 'user') DEFAULT 'user' COMMENT '角色',
    status ENUM('active', 'inactive', 'suspended') DEFAULT 'active' COMMENT '状态',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    last_login_at TIMESTAMP NULL COMMENT '最后登录时间',
    INDEX idx_username (username),
    INDEX idx_email (email),
    INDEX idx_role (role)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';
```

#### 4.2.2 团队表 (teams)
```sql
CREATE TABLE teams (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL COMMENT '团队名称',
    description TEXT COMMENT '团队描述',
    owner_id BIGINT NOT NULL COMMENT '负责人ID',
    status ENUM('active', 'inactive') DEFAULT 'active' COMMENT '状态',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (owner_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_owner_id (owner_id),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='团队表';
```

#### 4.2.3 团队成员表 (team_memberships)
```sql
CREATE TABLE team_memberships (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL COMMENT '用户ID',
    team_id BIGINT NOT NULL COMMENT '团队ID',
    role ENUM('owner', 'admin', 'member') DEFAULT 'member' COMMENT '团队角色',
    joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '加入时间',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (team_id) REFERENCES teams(id) ON DELETE CASCADE,
    UNIQUE KEY uk_user_team (user_id, team_id),
    INDEX idx_team_id (team_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='团队成员表';
```

#### 4.2.4 会话表 (conversations)
```sql
CREATE TABLE conversations (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL COMMENT '用户ID',
    team_id BIGINT NULL COMMENT '团队ID',
    agent_id BIGINT NULL COMMENT '关联的Agent ID',
    title VARCHAR(255) DEFAULT '新对话' COMMENT '对话标题',
    status ENUM('active', 'archived', 'deleted') DEFAULT 'active' COMMENT '状态',
    context_rounds INT DEFAULT 10 COMMENT '上下文轮数',
    metadata JSON COMMENT '元数据',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (team_id) REFERENCES teams(id) ON DELETE SET NULL,
    FOREIGN KEY (agent_id) REFERENCES agents(id) ON DELETE SET NULL,
    INDEX idx_user_id (user_id),
    INDEX idx_team_id (team_id),
    INDEX idx_status (status),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='会话表';
```

#### 4.2.5 消息表 (messages)
```sql
CREATE TABLE messages (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    conversation_id BIGINT NOT NULL COMMENT '会话ID',
    role ENUM('user', 'assistant', 'system') NOT NULL COMMENT '角色',
    content TEXT NOT NULL COMMENT '消息内容',
    message_type ENUM('text', 'image', 'file', 'code', 'system') DEFAULT 'text' COMMENT '消息类型',
    metadata JSON COMMENT '元数据（token使用量等）',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    FOREIGN KEY (conversation_id) REFERENCES conversations(id) ON DELETE CASCADE,
    INDEX idx_conversation_id (conversation_id),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='消息表';
```

#### 4.2.6 Agent表 (agents)
```sql
CREATE TABLE agents (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL COMMENT '创建者ID',
    team_id BIGINT NULL COMMENT '团队ID',
    name VARCHAR(100) NOT NULL COMMENT 'Agent名称',
    description TEXT COMMENT 'Agent描述',
    type ENUM('general', 'assistant', 'specialist', 'tool') DEFAULT 'general' COMMENT 'Agent类型',
    parent_id BIGINT NULL COMMENT '父Agent ID（层级式）',
    system_prompt TEXT COMMENT '系统提示词',
    config JSON COMMENT 'Agent配置（温度、最大token等）',
    llm_config_id BIGINT NULL COMMENT '关联的大模型配置ID',
    skills JSON COMMENT '关联的Skill列表',
    is_public BOOLEAN DEFAULT FALSE COMMENT '是否公开',
    status ENUM('active', 'inactive') DEFAULT 'active' COMMENT '状态',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (team_id) REFERENCES teams(id) ON DELETE SET NULL,
    FOREIGN KEY (parent_id) REFERENCES agents(id) ON DELETE SET NULL,
    FOREIGN KEY (llm_config_id) REFERENCES llm_configs(id) ON DELETE SET NULL,
    INDEX idx_user_id (user_id),
    INDEX idx_team_id (team_id),
    INDEX idx_parent_id (parent_id),
    INDEX idx_type (type),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Agent表';
```

#### 4.2.7 记忆表 (memories)
```sql
CREATE TABLE memories (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL COMMENT '用户ID',
    team_id BIGINT NULL COMMENT '团队ID',
    content TEXT NOT NULL COMMENT '记忆内容',
    type ENUM('preference', 'fact', 'task', 'experience') NOT NULL COMMENT '记忆类型',
    importance DECIMAL(3,2) DEFAULT 0.50 COMMENT '重要性（0-1）',
    tags JSON COMMENT '标签',
    source VARCHAR(100) COMMENT '来源（对话、Skill等）',
    metadata JSON COMMENT '元数据',
    access_count INT DEFAULT 0 COMMENT '访问次数',
    last_accessed_at TIMESTAMP NULL COMMENT '最后访问时间',
    expires_at TIMESTAMP NULL COMMENT '过期时间',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (team_id) REFERENCES teams(id) ON DELETE SET NULL,
    INDEX idx_user_id (user_id),
    INDEX idx_team_id (team_id),
    INDEX idx_type (type),
    INDEX idx_importance (importance),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='记忆表';
```

#### 4.2.8 Skill配置表 (skill_configs)
```sql
CREATE TABLE skill_configs (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NULL COMMENT '创建者ID（NULL表示预置）',
    team_id BIGINT NULL COMMENT '团队ID',
    name VARCHAR(100) NOT NULL COMMENT 'Skill名称',
    display_name VARCHAR(100) NOT NULL COMMENT '显示名称',
    description TEXT COMMENT 'Skill描述',
    type VARCHAR(50) NOT NULL COMMENT 'Skill类型',
    version VARCHAR(20) DEFAULT '1.0.0' COMMENT '版本',
    config JSON NOT NULL COMMENT 'Skill配置',
    file_path VARCHAR(255) COMMENT 'Skill文件路径',
    is_builtin BOOLEAN DEFAULT FALSE COMMENT '是否预置',
    is_sensitive BOOLEAN DEFAULT FALSE COMMENT '是否包含敏感操作',
    status ENUM('active', 'inactive', 'deprecated') DEFAULT 'active' COMMENT '状态',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL,
    FOREIGN KEY (team_id) REFERENCES teams(id) ON DELETE SET NULL,
    INDEX idx_user_id (user_id),
    INDEX idx_team_id (team_id),
    INDEX idx_type (type),
    INDEX idx_is_builtin (is_builtin),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Skill配置表';
```

#### 4.2.9 RAG文档表 (rag_documents)
```sql
CREATE TABLE rag_documents (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL COMMENT '用户ID',
    team_id BIGINT NULL COMMENT '团队ID',
    title VARCHAR(255) NOT NULL COMMENT '文档标题',
    content TEXT NOT NULL COMMENT '文档内容',
    doc_type ENUM('pdf', 'markdown', 'text', 'code', 'web') NOT NULL COMMENT '文档类型',
    file_path VARCHAR(255) COMMENT '文件路径',
    file_size BIGINT COMMENT '文件大小（字节）',
    chunk_count INT DEFAULT 0 COMMENT '分块数量',
    vector_collection VARCHAR(100) COMMENT '向量集合名称',
    es_index VARCHAR(100) COMMENT 'Elasticsearch索引',
    metadata JSON COMMENT '元数据',
    status ENUM('processing', 'indexed', 'failed') DEFAULT 'processing' COMMENT '状态',
    error_message TEXT COMMENT '错误信息',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (team_id) REFERENCES teams(id) ON DELETE SET NULL,
    INDEX idx_user_id (user_id),
    INDEX idx_team_id (team_id),
    INDEX idx_doc_type (doc_type),
    INDEX idx_status (status),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='RAG文档表';
```

#### 4.2.10 用户配置表 (user_configs)
```sql
CREATE TABLE user_configs (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL COMMENT '用户ID',
    preferences JSON COMMENT '用户偏好设置',
    theme VARCHAR(20) DEFAULT 'light' COMMENT '主题',
    language VARCHAR(10) DEFAULT 'zh-CN' COMMENT '语言',
    timezone VARCHAR(50) DEFAULT 'Asia/Shanghai' COMMENT '时区',
    notification_settings JSON COMMENT '通知设置',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    UNIQUE KEY uk_user_id (user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户配置表';
```

#### 4.2.11 大模型配置表 (llm_configs)
```sql
CREATE TABLE llm_configs (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL COMMENT '用户ID',
    provider VARCHAR(50) NOT NULL COMMENT '提供商（openai, anthropic, qwen等）',
    model VARCHAR(100) NOT NULL COMMENT '模型名称',
    api_key VARCHAR(255) COMMENT 'API密钥（加密存储）',
    api_base VARCHAR(255) COMMENT 'API基础URL',
    config JSON COMMENT '模型配置（温度、最大token等）',
    is_default BOOLEAN DEFAULT FALSE COMMENT '是否默认',
    status ENUM('active', 'inactive') DEFAULT 'active' COMMENT '状态',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user_id (user_id),
    INDEX idx_provider (provider),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='大模型配置表';
```

#### 4.2.12 沙箱执行日志表 (sandbox_logs)
```sql
CREATE TABLE sandbox_logs (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL COMMENT '用户ID',
    team_id BIGINT NULL COMMENT '团队ID',
    conversation_id BIGINT NULL COMMENT '会话ID',
    command TEXT NOT NULL COMMENT '执行的命令/代码',
    output TEXT COMMENT '执行输出',
    error TEXT COMMENT '错误信息',
    status ENUM('pending', 'running', 'success', 'failed') DEFAULT 'pending' COMMENT '状态',
    execution_time INT COMMENT '执行时间（毫秒）',
    resource_usage JSON COMMENT '资源使用情况',
    is_sensitive BOOLEAN DEFAULT FALSE COMMENT '是否敏感操作',
    confirmed_at TIMESTAMP NULL COMMENT '确认时间',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (team_id) REFERENCES teams(id) ON DELETE SET NULL,
    FOREIGN KEY (conversation_id) REFERENCES conversations(id) ON DELETE SET NULL,
    INDEX idx_user_id (user_id),
    INDEX idx_team_id (team_id),
    INDEX idx_conversation_id (conversation_id),
    INDEX idx_status (status),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='沙箱执行日志表';
```

#### 4.2.13 飞书绑定表 (feishu_bindings)
```sql
CREATE TABLE feishu_bindings (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL COMMENT '用户ID',
    open_id VARCHAR(100) COMMENT '飞书Open ID',
    union_id VARCHAR(100) COMMENT '飞书Union ID',
    name VARCHAR(100) COMMENT '飞书昵称',
    avatar VARCHAR(255) COMMENT '飞书头像',
    app_id VARCHAR(100) NOT NULL COMMENT '飞书应用ID',
    status ENUM('active', 'inactive') DEFAULT 'active' COMMENT '状态',
    last_sync_at TIMESTAMP NULL COMMENT '最后同步时间',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    UNIQUE KEY uk_user_app (user_id, app_id),
    INDEX idx_open_id (open_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='飞书绑定表';
```

#### 4.2.14 操作日志表 (operation_logs)
```sql
CREATE TABLE operation_logs (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL COMMENT '用户ID',
    action VARCHAR(50) NOT NULL COMMENT '操作类型',
    resource VARCHAR(100) COMMENT '资源类型',
    resource_id BIGINT COMMENT '资源ID',
    details JSON COMMENT '操作详情',
    ip_address VARCHAR(45) COMMENT 'IP地址',
    user_agent VARCHAR(500) COMMENT '用户代理',
    status ENUM('success', 'failed') DEFAULT 'success' COMMENT '状态',
    error_message TEXT COMMENT '错误信息',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user_id (user_id),
    INDEX idx_action (action),
    INDEX idx_resource (resource),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='操作日志表';
```

### 4.3 索引设计

#### 4.3.1 性能优化索引
- 用户表：username, email, role
- 会话表：user_id, team_id, status, created_at
- 消息表：conversation_id, created_at
- Agent表：user_id, team_id, parent_id, type, status
- 记忆表：user_id, team_id, type, importance, created_at
- RAG文档表：user_id, team_id, doc_type, status, created_at
- 沙箱日志表：user_id, team_id, conversation_id, status, created_at

#### 4.3.2 复合索引
- messages: (conversation_id, created_at)
- conversations: (user_id, status, created_at)
- memories: (user_id, type, importance, created_at)

---

## 5. API接口设计

### 5.1 认证授权接口

#### 5.1.1 用户注册
```
POST /api/v1/auth/register
Request:
{
    "username": "string",
    "email": "string",
    "password": "string"
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "user_id": 1,
        "username": "string",
        "email": "string"
    }
}
```

#### 5.1.2 用户登录
```
POST /api/v1/auth/login
Request:
{
    "username": "string",
    "password": "string"
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "access_token": "string",
        "refresh_token": "string",
        "expires_in": 7200,
        "user": {
            "id": 1,
            "username": "string",
            "email": "string",
            "role": "user"
        }
    }
}
```

#### 5.1.3 Token刷新
```
POST /api/v1/auth/refresh
Request:
{
    "refresh_token": "string"
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "access_token": "string",
        "expires_in": 7200
    }
}
```

#### 5.1.4 用户注销
```
POST /api/v1/auth/logout
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success"
}
```

### 5.2 用户管理接口

#### 5.2.1 获取用户信息
```
GET /api/v1/users/me
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "id": 1,
        "username": "string",
        "email": "string",
        "role": "user",
        "created_at": "2024-01-01T00:00:00Z"
    }
}
```

#### 5.2.2 更新用户信息
```
PUT /api/v1/users/me
Headers: Authorization: Bearer {token}
Request:
{
    "email": "string",
    "password": "string"
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "id": 1,
        "username": "string",
        "email": "string"
    }
}
```

### 5.3 团队管理接口

#### 5.3.1 创建团队
```
POST /api/v1/teams
Headers: Authorization: Bearer {token}
Request:
{
    "name": "string",
    "description": "string"
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "id": 1,
        "name": "string",
        "description": "string",
        "owner_id": 1
    }
}
```

#### 5.3.2 获取团队列表
```
GET /api/v1/teams
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "teams": [
            {
                "id": 1,
                "name": "string",
                "description": "string",
                "owner_id": 1,
                "member_count": 5
            }
        ],
        "total": 10
    }
}
```

#### 5.3.3 邀请成员
```
POST /api/v1/teams/{team_id}/members
Headers: Authorization: Bearer {token}
Request:
{
    "user_id": 2,
    "role": "member"
}
Response:
{
    "code": 0,
    "message": "success"
}
```

### 5.4 Agent管理接口

#### 5.4.1 创建Agent
```
POST /api/v1/agents
Headers: Authorization: Bearer {token}
Request:
{
    "name": "string",
    "description": "string",
    "type": "general",
    "system_prompt": "string",
    "config": {
        "temperature": 0.7,
        "max_tokens": 2000
    },
    "skills": ["skill1", "skill2"]
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "id": 1,
        "name": "string",
        "description": "string",
        "type": "general",
        "status": "active"
    }
}
```

#### 5.4.2 获取Agent列表
```
GET /api/v1/agents?team_id=1&type=general&page=1&page_size=20
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "agents": [
            {
                "id": 1,
                "name": "string",
                "description": "string",
                "type": "general",
                "status": "active"
            }
        ],
        "total": 10
    }
}
```

#### 5.4.3 获取Agent详情
```
GET /api/v1/agents/{agent_id}
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "id": 1,
        "name": "string",
        "description": "string",
        "type": "general",
        "system_prompt": "string",
        "config": {},
        "skills": [],
        "status": "active"
    }
}
```

#### 5.4.4 更新Agent
```
PUT /api/v1/agents/{agent_id}
Headers: Authorization: Bearer {token}
Request:
{
    "name": "string",
    "description": "string",
    "system_prompt": "string",
    "config": {}
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "id": 1,
        "name": "string",
        "description": "string"
    }
}
```

#### 5.4.5 删除Agent
```
DELETE /api/v1/agents/{agent_id}
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success"
}
```

### 5.5 对话接口

#### 5.5.1 创建会话
```
POST /api/v1/conversations
Headers: Authorization: Bearer {token}
Request:
{
    "agent_id": 1,
    "title": "string"
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "id": 1,
        "agent_id": 1,
        "title": "string",
        "created_at": "2024-01-01T00:00:00Z"
    }
}
```

#### 5.5.2 获取会话列表
```
GET /api/v1/conversations?agent_id=1&status=active&page=1&page_size=20
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "conversations": [
            {
                "id": 1,
                "title": "string",
                "created_at": "2024-01-01T00:00:00Z",
                "updated_at": "2024-01-01T00:00:00Z",
                "message_count": 10
            }
        ],
        "total": 20
    }
}
```

#### 5.5.3 发送消息（流式）
```
POST /api/v1/conversations/{conversation_id}/messages
Headers: Authorization: Bearer {token}
Request:
{
    "content": "string",
    "message_type": "text"
}
Response: (流式返回)
data: {"type":"message","content":"你好"}
data: {"type":"message","content":"！"}
data: {"type":"message","content":"有"}
data: {"type":"message","content":"什么"}
data: {"type":"message","content":"我可以"}
data: {"type":"message","content":"帮助你的"}
data: {"type":"done","usage":{"prompt_tokens":10,"completion_tokens":8,"total_tokens":18}}
```

#### 5.5.4 获取消息历史
```
GET /api/v1/conversations/{conversation_id}/messages?page=1&page_size=50
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "messages": [
            {
                "id": 1,
                "role": "user",
                "content": "string",
                "message_type": "text",
                "created_at": "2024-01-01T00:00:00Z"
            }
        ],
        "total": 100
    }
}
```

#### 5.5.5 删除会话
```
DELETE /api/v1/conversations/{conversation_id}
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success"
}
```

### 5.6 Skill管理接口

#### 5.6.1 获取预置Skill列表
```
GET /api/v1/skills/builtin
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "skills": [
            {
                "name": "weather",
                "display_name": "天气查询",
                "description": "查询各地天气信息",
                "type": "tool",
                "is_sensitive": false
            }
        ]
    }
}
```

#### 5.6.2 创建自定义Skill
```
POST /api/v1/skills
Headers: Authorization: Bearer {token}
Request:
{
    "name": "string",
    "display_name": "string",
    "description": "string",
    "type": "tool",
    "config": {},
    "code": "string"
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "id": 1,
        "name": "string",
        "display_name": "string"
    }
}
```

#### 5.6.3 从Hub下载Skill
```
POST /api/v1/skills/download
Headers: Authorization: Bearer {token}
Request:
{
    "skill_id": "string",
    "version": "1.0.0"
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "skill_id": 1,
        "name": "string"
    }
}
```

#### 5.6.4 上传Skill到Hub
```
POST /api/v1/skills/upload
Headers: Authorization: Bearer {token}
Request:
{
    "skill_id": 1
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "hub_skill_id": "string",
        "version": "1.0.0"
    }
}
```

### 5.7 RAG接口

#### 5.7.1 上传文档
```
POST /api/v1/rag/documents
Headers: Authorization: Bearer {token}
Content-Type: multipart/form-data
Request:
{
    "file": binary,
    "team_id": 1
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "id": 1,
        "title": "document.pdf",
        "doc_type": "pdf",
        "status": "processing"
    }
}
```

#### 5.7.2 获取文档列表
```
GET /api/v1/rag/documents?team_id=1&doc_type=pdf&page=1&page_size=20
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "documents": [
            {
                "id": 1,
                "title": "document.pdf",
                "doc_type": "pdf",
                "chunk_count": 100,
                "status": "indexed",
                "created_at": "2024-01-01T00:00:00Z"
            }
        ],
        "total": 10
    }
}
```

#### 5.7.3 检索文档
```
POST /api/v1/rag/search
Headers: Authorization: Bearer {token}
Request:
{
    "query": "string",
    "team_id": 1,
    "top_k": 5,
    "search_type": "hybrid"  // vector, keyword, hybrid
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "results": [
            {
                "document_id": 1,
                "content": "string",
                "score": 0.95,
                "metadata": {}
            }
        ]
    }
}
```

#### 5.7.4 删除文档
```
DELETE /api/v1/rag/documents/{document_id}
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success"
}
```

### 5.8 配置管理接口

#### 5.8.1 获取大模型配置列表
```
GET /api/v1/llm-configs
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "configs": [
            {
                "id": 1,
                "provider": "openai",
                "model": "gpt-4",
                "is_default": true,
                "status": "active"
            }
        ]
    }
}
```

#### 5.8.2 添加大模型配置
```
POST /api/v1/llm-configs
Headers: Authorization: Bearer {token}
Request:
{
    "provider": "openai",
    "model": "gpt-4",
    "api_key": "string",
    "config": {
        "temperature": 0.7,
        "max_tokens": 2000
    }
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "id": 1,
        "provider": "openai",
        "model": "gpt-4"
    }
}
```

#### 5.8.3 设置默认模型
```
PUT /api/v1/llm-configs/{config_id}/default
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success"
}
```

#### 5.8.4 获取用户配置
```
GET /api/v1/users/me/config
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "theme": "light",
        "language": "zh-CN",
        "timezone": "Asia/Shanghai",
        "preferences": {}
    }
}
```

#### 5.8.5 更新用户配置
```
PUT /api/v1/users/me/config
Headers: Authorization: Bearer {token}
Request:
{
    "theme": "dark",
    "language": "en-US"
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "theme": "dark",
        "language": "en-US"
    }
}
```

### 5.9 飞书集成接口

#### 5.9.1 飞书Webhook接收
```
POST /api/v1/integrations/feishu/webhook
Request:
{
    "challenge": "string",
    "token": "string",
    "type": "url_verification"
}

或

{
    "schema": "2.0",
    "header": {},
    "event": {
        "timestamp": 1704067200000,
        "event_type": "im.message.receive_v1",
        "event_id": "xxx",
        "context": {}
    }
}
Response:
{
    "code": 0,
    "challenge": "string"
}
```

#### 5.9.2 获取飞书绑定状态
```
GET /api/v1/integrations/feishu/bindings
Headers: Authorization: Bearer {token}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "is_bound": true,
        "open_id": "string",
        "name": "string"
    }
}
```

#### 5.9.3 发送飞书消息
```
POST /api/v1/integrations/feishu/messages
Headers: Authorization: Bearer {token}
Request:
{
    "open_id": "string",
    "msg_type": "text",
    "content": {
        "text": "string"
    }
}
Response:
{
    "code": 0,
    "message": "success",
    "data": {
        "message_id": "string"
    }
}
```

### 5.10 WebSocket接口

#### 5.10.1 连接WebSocket
```
ws://localhost:8000/api/v1/ws/chat?token={token}
```

消息格式：
```json
{
    "type": "message",
    "conversation_id": 1,
    "content": "你好",
    "message_type": "text"
}
```

响应格式（流式）：
```json
{
    "type": "chunk",
    "content": "你"
}
```

```json
{
    "type": "chunk",
    "content": "好"
}
```

```json
{
    "type": "done",
    "usage": {
        "prompt_tokens": 10,
        "completion_tokens": 2,
        "total_tokens": 12
    }
}
```

---

## 6. 核心功能设计

### 6.1 Agent编排系统

#### 6.1.1 设计思路
使用LangGraph实现Agent的编排，支持层级式多Agent协同。

#### 6.1.2 架构设计
```
┌─────────────────────────────────────────────────────────┐
│                    Agent Orchestrator                    │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────┐       ┌──────────────┐              │
│  │  Master Agent│       │   LangGraph  │              │
│  │  (主Agent)   │◄─────►│   编排引擎   │              │
│  └──────────────┘       └──────────────┘              │
│         │                       │                       │
│         │                       │                       │
│         ▼                       ▼                       │
│  ┌──────────────┐       ┌──────────────┐              │
│  │   Tool Agent │       │   RAG Agent  │              │
│  │  (工具Agent) │       │  (检索Agent) │              │
│  └──────────────┘       └──────────────┘              │
│         │                       │                       │
│         │                       │                       │
│         ▼                       ▼                       │
│  ┌──────────────┐       ┌──────────────┐              │
│  │   Code Agent │       │  Memory Agent│              │
│  │  (代码Agent) │       │  (记忆Agent) │              │
│  └──────────────┘       └──────────────┘              │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

#### 6.1.3 实现要点
1. **主Agent**：负责理解用户意图，调度子Agent
2. **子Agent**：专业化处理特定任务
3. **状态管理**：使用LangGraph的State管理对话状态
4. **路由机制**：基于任务类型自动路由到合适的Agent
5. **结果汇总**：子Agent结果汇总给主Agent生成最终回复

### 6.2 记忆管理系统

#### 6.2.1 记忆分类
- **短期记忆**：对话上下文（可配置轮数，默认10轮）
- **长期记忆**：
  - 用户偏好（preference）
  - 事实信息（fact）
  - 任务历史（task）
  - 经验总结（experience）

#### 6.2.2 记忆存储
```python
class MemoryManager:
    def add_memory(self, user_id, content, type, importance):
        """添加记忆"""
        
    def retrieve_memories(self, user_id, query, limit=5):
        """检索相关记忆"""
        
    def summarize_memories(self, user_id, days=30):
        """总结长期记忆"""
        
    def cleanup_old_memories(self, user_id, days=90):
        """清理过期记忆"""
```

#### 6.2.3 记忆检索
1. **关键词匹配**：基于tags和content
2. **语义检索**：使用向量相似度
3. **重要性排序**：结合importance和access_count
4. **时效性过滤**：优先检索最近的记忆

### 6.3 Skill系统

#### 6.3.1 Skill架构
```
Skill Hub (官方)
    │
    ▼
Skill Registry (本地注册表)
    │
    ▼
Skill Loader (加载器)
    │
    ▼
Skill Executor (执行器)
    │
    ▼
Skill Manager (管理器)
```

#### 6.3.2 Skill定义
```python
class BaseSkill:
    """Skill基类"""
    
    @property
    def name(self) -> str:
        """Skill名称"""
        
    @property
    def description(self) -> str:
        """Skill描述"""
        
    @property
    def is_sensitive(self) -> bool:
        """是否敏感操作"""
        
    async def execute(self, **kwargs) -> Any:
        """执行Skill"""
        
    async def confirm(self, **kwargs) -> bool:
        """敏感操作确认"""
```

#### 6.3.3 预置Skill列表
1. **天气查询** (weather)
2. **代码Review** (code_review)
3. **PDF读取** (pdf_reader)
4. **Word处理** (word_processor)
5. **Web搜索** (web_search)
6. **文件操作** (file_operations)
7. **代码执行** (code_execution)

#### 6.3.4 Skill Hub集成
- **下载**：从官方Hub下载Skill
- **上传**：用户自定义Skill上传到Hub
- **版本管理**：支持Skill版本控制
- **依赖管理**：自动安装Skill依赖

### 6.4 沙箱执行系统

#### 6.4.1 Daytona集成
```python
class SandboxManager:
    def create_environment(self, user_id):
        """创建沙箱环境"""
        
    def execute_code(self, user_id, code, timeout=30):
        """执行代码"""
        
    def execute_command(self, user_id, command, timeout=30):
        """执行命令"""
        
    def list_files(self, user_id, path="."):
        """列出文件"""
        
    def read_file(self, user_id, path):
        """读取文件"""
        
    def write_file(self, user_id, path, content):
        """写入文件"""
        
    def cleanup(self, user_id):
        """清理沙箱"""
```

#### 6.4.2 资源限制
- **执行时间**：默认30秒，可配置
- **内存限制**：512MB
- **磁盘限制**：1GB
- **网络限制**：仅允许特定域名

#### 6.4.3 敏感操作确认
1. **CLI模式**：用户输入"yes"确认
2. **Web模式**：弹出确认对话框
3. **记录日志**：所有敏感操作记录到sandbox_logs表

### 6.5 RAG检索系统

#### 6.5.1 文档处理流程
```
文档上传
    │
    ▼
格式识别（PDF/Markdown/Text/Code）
    │
    ▼
文本提取
    │
    ▼
分块（Chunking）
    │
    ▼
向量化（Embedding）
    │
    ├─────────────┐
    ▼             ▼
Milvus       Elasticsearch
(向量索引)    (关键词索引)
```

#### 6.5.2 混合检索
```python
class RAGRetriever:
    def hybrid_search(self, query, top_k=5):
        """混合检索"""
        # 向量检索
        vector_results = self.vector_search(query, top_k=top_k)
        # 关键词检索
        keyword_results = self.keyword_search(query, top_k=top_k)
        # 结果融合（Reciprocal Rank Fusion）
        return self.rerank(vector_results, keyword_results)
```

#### 6.5.3 分块策略
- **固定大小**：每块512-1024 tokens
- **重叠**：相邻块重叠20%
- **语义分割**：基于段落、章节

### 6.6 多Agent协同机制

#### 6.6.1 层级式协同
```
用户请求
    │
    ▼
Master Agent (理解意图、任务分解)
    │
    ├──────────────┬──────────────┐
    ▼              ▼              ▼
Tool Agent     RAG Agent     Code Agent
(工具调用)     (信息检索)    (代码生成)
    │              │              │
    └──────────────┴──────────────┘
                    │
                    ▼
Master Agent (结果汇总)
                    │
                    ▼
用户回复
```

#### 6.6.2 Agent通信
- **消息传递**：通过LangGraph的State共享数据
- **结果聚合**：子Agent结果汇总到主Agent
- **冲突解决**：主Agent协调冲突的子Agent结果

---

## 7. 前端设计

### 7.1 页面结构

```
┌─────────────────────────────────────────────────────────┐
│                        顶部导航栏                        │
│   Logo | 聊天 | Agent管理 | RAG管理 | 配置 | 用户头像   │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────┐      ┌───────────────────────────┐   │
│  │              │      │                           │   │
│  │   会话列表    │      │      聊天区域            │   │
│  │              │      │                           │   │
│  │  - 新对话    │      │  ┌─────────────────────┐  │   │
│  │  - 对话1     │      │  │   消息列表           │  │   │
│  │  - 对话2     │      │  │                     │  │   │
│  │  - 对话3     │      │  │  用户: 你好          │  │   │
│  │              │      │  │  Agent: 你好！有     │  │   │
│  └──────────────┘      │  │  什么我可以帮助你的 │  │   │
│                         │  │                     │  │   │
│                         │  └─────────────────────┘  │   │
│                         │                           │   │
│                         │  ┌─────────────────────┐  │   │
│                         │  │   输入框             │  │   │
│                         │  │  [输入消息...] [发送]│  │   │
│                         │  └─────────────────────┘  │   │
│                         └───────────────────────────┘   │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

### 7.2 主要页面

#### 7.2.1 聊天页面
- **会话列表**：显示所有对话，支持搜索、过滤
- **聊天区域**：显示消息历史，支持流式输出
- **输入框**：支持文本输入，多行输入
- **功能按钮**：发送、上传文件、调用Skill等

#### 7.2.2 Agent管理页面
- **Agent列表**：显示所有Agent，支持创建、编辑、删除
- **Agent详情**：查看Agent配置、关联的Skill
- **Agent配置**：系统提示词、模型选择、参数配置

#### 7.2.3 RAG管理页面
- **文档列表**：显示已上传的文档，支持删除
- **文档上传**：支持PDF、Markdown、Text文件上传
- **检索测试**：测试文档检索效果

#### 7.2.4 Skill管理页面
- **预置Skill**：显示预置的Skill列表
- **自定义Skill**：显示用户自定义的Skill
- **Skill Hub**：浏览和下载官方Skill
- **Skill编辑器**：编辑自定义Skill

#### 7.2.5 配置页面
- **大模型配置**：添加、配置、切换大模型
- **用户设置**：主题、语言、时区等偏好设置
- **团队管理**：创建团队、邀请成员
- **飞书绑定**：绑定飞书账号

### 7.3 组件设计

#### 7.3.1 Message组件
```typescript
interface MessageProps {
  role: 'user' | 'assistant' | 'system';
  content: string;
  messageType: 'text' | 'image' | 'file' | 'code';
  timestamp: Date;
  streaming?: boolean;
}
```

#### 7.3.2 AgentCard组件
```typescript
interface AgentCardProps {
  agent: Agent;
  onEdit: (agent: Agent) => void;
  onDelete: (agentId: number) => void;
}
```

#### 7.3.3 SkillCard组件
```typescript
interface SkillCardProps {
  skill: Skill;
  onInstall: (skill: Skill) => void;
  onConfigure: (skill: Skill) => void;
}
```

### 7.4 状态管理

使用Zustand进行状态管理：

```typescript
interface ChatStore {
  conversations: Conversation[];
  currentConversation: Conversation | null;
  messages: Message[];
  isStreaming: boolean;
  
  fetchConversations: () => Promise<void>;
  createConversation: (agentId: number) => Promise<void>;
  sendMessage: (content: string) => Promise<void>;
  streamMessage: (content: string) => void;
}
```

### 7.5 路由设计

```typescript
const routes = [
  { path: '/', component: ChatPage },
  { path: '/agents', component: AgentListPage },
  { path: '/agents/:id', component: AgentDetailPage },
  { path: '/agents/new', component: AgentCreatePage },
  { path: '/rag', component: RAGPage },
  { path: '/skills', component: SkillPage },
  { path: '/config', component: ConfigPage },
  { path: '/config/llm', component: LLMConfigPage },
  { path: '/config/teams', component: TeamPage },
];
```

---

## 8. 集成方案

### 8.1 大模型集成

#### 8.1.1 支持的模型
- **OpenAI**: GPT-4, GPT-3.5-turbo
- **Anthropic**: Claude 3 Opus, Sonnet, Haiku
- **阿里云**: 通义千问
- **百度**: 文心一言
- **其他**: 通过LangChain统一接口

#### 8.1.2 统一接口
```python
class LLMAdapter:
    def __init__(self, provider, model, api_key, config):
        self.provider = provider
        self.model = model
        self.client = self._create_client()
        
    def _create_client(self):
        """创建LLM客户端"""
        if self.provider == 'openai':
            return ChatOpenAI(
                model=self.model,
                api_key=self.api_key,
                **self.config
            )
        elif self.provider == 'anthropic':
            return ChatAnthropic(
                model=self.model,
                api_key=self.api_key,
                **self.config
            )
        # ... 其他提供商
        
    async def chat(self, messages):
        """发送聊天请求"""
        return await self.client.ainvoke(messages)
        
    async def stream_chat(self, messages):
        """流式聊天"""
        async for chunk in self.client.astream(messages):
            yield chunk
```

### 8.2 飞书集成

#### 8.2.1 应用配置
- **应用类型**: 企业自建应用
- **权限配置**:
  - 获取用户基本信息
  - 发送消息
  - 接收消息

#### 8.2.2 Webhook处理
```python
@router.post("/integrations/feishu/webhook")
async def feishu_webhook(request: FeishuWebhookRequest):
    if request.type == "url_verification":
        # URL验证
        return {"challenge": request.challenge}
    elif request.type == "event_callback":
        # 处理消息事件
        await handle_feishu_message(request.event)
        return {"code": 0}
```

#### 8.2.3 消息处理流程
1. 接收飞书Webhook消息
2. 解析消息内容
3. 查找绑定的用户
4. 创建或获取会话
5. 调用Agent处理
6. 发送回复到飞书

### 8.3 沙箱集成

#### 8.3.1 Daytona配置
```python
DAYTONA_CONFIG = {
    "api_base": os.getenv("DAYTONA_API_BASE", "http://localhost:3000"),
    "api_key": os.getenv("DAYTONA_API_KEY"),
    "default_timeout": 30,
    "max_memory": "512m",
    "max_disk": "1g"
}
```

#### 8.3.2 环境管理
```python
class SandboxEnvironment:
    def __init__(self, user_id):
        self.user_id = user_id
        self.env_id = self._get_or_create_env()
        
    async def execute(self, code):
        """执行代码"""
        response = await http_client.post(
            f"{DAYTONA_CONFIG['api_base']}/envs/{self.env_id}/execute",
            json={"code": code},
            timeout=DAYTONA_CONFIG['default_timeout']
        )
        return response.json()
```

---

## 9. 安全设计

### 9.1 认证授权

#### 9.1.1 JWT认证
```python
def create_access_token(user_id: int) -> str:
    """创建访问令牌"""
    payload = {
        "user_id": user_id,
        "exp": datetime.utcnow() + timedelta(hours=2)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")

def verify_token(token: str) -> dict:
    """验证令牌"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

#### 9.1.2 权限控制
```python
def require_permission(permission: str):
    """权限装饰器"""
    def decorator(func):
        async def wrapper(*args, **kwargs):
            user = get_current_user()
            if not has_permission(user, permission):
                raise HTTPException(status_code=403, detail="Permission denied")
            return await func(*args, **kwargs)
        return wrapper
    return decorator
```

### 9.2 数据加密

#### 9.2.1 API密钥加密
```python
from cryptography.fernet import Fernet

cipher = Fernet(ENCRYPTION_KEY)

def encrypt_api_key(api_key: str) -> str:
    """加密API密钥"""
    return cipher.encrypt(api_key.encode()).decode()

def decrypt_api_key(encrypted_key: str) -> str:
    """解密API密钥"""
    return cipher.decrypt(encrypted_key.encode()).decode()
```

### 9.3 API安全

#### 9.3.1 速率限制
```python
from slowapi import Limiter

limiter = Limiter(key_func=get_remote_address)

@app.post("/api/v1/chat")
@limiter.limit("10/minute")
async def chat(request: Request, message: Message):
    """聊天接口，每分钟最多10次"""
    ...
```

#### 9.3.2 输入验证
```python
from pydantic import BaseModel, validator

class MessageCreate(BaseModel):
    content: str
    
    @validator('content')
    def validate_content(cls, v):
        if len(v) > 10000:
            raise ValueError('Content too long')
        return v
```

### 9.4 沙箱安全

#### 9.4.1 资源限制
- 执行时间限制：30秒
- 内存限制：512MB
- 磁盘限制：1GB
- 网络访问：白名单模式

#### 9.4.2 敏感操作确认
```python
async def confirm_sensitive_operation(user_id: int, operation: str):
    """确认敏感操作"""
    # 发送确认请求
    # 等待用户确认
    # 记录操作日志
```

---

## 10. 运维方案

### 10.1 日志系统

#### 10.1.1 日志格式
```python
from loguru import logger

logger.add(
    "logs/app_{time:YYYY-MM-DD}.log",
    rotation="00:00",
    retention="30 days",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {name}:{function}:{line} - {message}"
)
```

#### 10.1.2 日志分类
- **应用日志**：INFO级别，记录业务逻辑
- **错误日志**：ERROR级别，记录异常信息
- **访问日志**：记录API访问
- **操作日志**：记录用户操作

### 10.2 监控告警

#### 10.2.1 Prometheus指标
```python
from prometheus_fastapi_instrumentator import Instrumentator

Instrumentator().instrument(app).expose(app)
```

#### 10.2.2 监控指标
- **系统指标**：CPU、内存、磁盘、网络
- **应用指标**：QPS、响应时间、错误率
- **业务指标**：活跃用户数、消息数、Agent调用次数

#### 10.2.3 告警规则
```yaml
groups:
  - name: alert_rules
    rules:
      - alert: HighErrorRate
        expr: rate(http_requests_total{status=~"5.."}[5m]) > 0.1
        for: 5m
        annotations:
          summary: "High error rate detected"
```

### 10.3 备份恢复

#### 10.3.1 数据库备份
```bash
# 每日备份
mysqldump -u root -p xclaw > backup/xclaw_$(date +%Y%m%d).sql

# 保留7天
find backup -name "xclaw_*.sql" -mtime +7 -delete
```

#### 10.3.2 向量数据备份
```bash
# Milvus数据备份
docker exec milvus-standalone cp /var/lib/milvus /backup/milvus_$(date +%Y%m%d) -r
```

### 10.4 部署流程

#### 10.4.1 Docker Compose部署
```yaml
version: '3.8'
services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=mysql://user:pass@mysql:3306/xclaw
      - REDIS_URL=redis://redis:6379
    depends_on:
      - mysql
      - redis
      - milvus
      
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
      
  mysql:
    image: mysql:8.0
    environment:
      - MYSQL_ROOT_PASSWORD=rootpass
      - MYSQL_DATABASE=xclaw
    volumes:
      - mysql_data:/var/lib/mysql
      
  redis:
    image: redis:7.0
    volumes:
      - redis_data:/data
      
  milvus:
    image: milvusdb/milvus:latest
    volumes:
      - milvus_data:/var/lib/milvus
```

#### 10.4.2 部署脚本
```bash
#!/bin/bash
# deploy.sh

# 拉取最新代码
git pull origin main

# 构建镜像
docker-compose build

# 启动服务
docker-compose up -d

# 执行数据库迁移
docker-compose exec backend alembic upgrade head

# 重启服务
docker-compose restart
```

---

## 11. 开发规范

### 11.1 代码规范

#### 11.1.1 Python代码规范
- 遵循PEP 8规范
- 使用类型注解（Type Hints）
- 文档字符串（Docstrings）
```python
from typing import Optional

def create_user(
    username: str,
    email: str,
    password: str
) -> Optional[User]:
    """
    创建新用户
    
    Args:
        username: 用户名
        email: 邮箱
        password: 密码
        
    Returns:
        User对象，创建失败返回None
        
    Raises:
        ValueError: 参数验证失败
    """
    pass
```

#### 11.1.2 TypeScript代码规范
- 使用ESLint + Prettier
- 严格的TypeScript配置
- 函数注释
```typescript
interface User {
  id: number;
  username: string;
  email: string;
}

/**
 * 创建新用户
 * @param username 用户名
 * @param email 邮箱
 * @param password 密码
 * @returns 用户对象
 */
async function createUser(
  username: string,
  email: string,
  password: string
): Promise<User> {
  // ...
}
```

### 11.2 Git工作流

#### 11.2.1 分支策略
- `main`: 主分支，生产环境
- `develop`: 开发分支
- `feature/*`: 功能分支
- `bugfix/*`: 修复分支
- `release/*`: 发布分支

#### 11.2.2 Commit规范
```
<type>(<scope>): <subject>

<body>

<footer>
```

类型：
- `feat`: 新功能
- `fix`: 修复bug
- `docs`: 文档更新
- `style`: 代码格式调整
- `refactor`: 重构
- `test`: 测试
- `chore`: 构建/工具

示例：
```
feat(auth): add JWT token refresh

- Implement token refresh endpoint
- Add refresh token rotation
- Update token validation logic

Closes #123
```

### 11.3 测试规范

#### 11.3.1 单元测试
```python
import pytest
from app.services.user_service import UserService

def test_create_user():
    service = UserService()
    user = service.create_user("test", "test@example.com", "password")
    assert user.username == "test"
    assert user.email == "test@example.com"
```

#### 11.3.2 集成测试
```python
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_login():
    response = client.post("/api/v1/auth/login", json={
        "username": "test",
        "password": "password"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()["data"]
```

### 11.4 文档规范

#### 11.4.1 API文档
- 使用FastAPI自动生成Swagger文档
- 访问：`http://localhost:8000/docs`

#### 11.4.2 README.md
```markdown
# X-Claw 个人助理Agent系统

## 项目简介
...

## 快速开始
...

## 开发指南
...

## API文档
...

## 部署指南
...
```

---

## 12. 第一期开发计划

### 12.1 任务分解

#### 第1-2周：项目初始化
- [ ] 搭建项目脚手架（前后端）
- [ ] 配置开发环境
- [ ] 数据库设计与初始化
- [ ] 基础中间件（认证、日志、错误处理）
- [ ] Docker Compose配置

#### 第3-4周：用户与权限系统
- [ ] 用户注册/登录
- [ ] JWT认证
- [ ] 基础权限控制
- [ ] 用户配置管理
- [ ] 前端登录页面

#### 第5-6周：Agent基础功能
- [ ] Agent模型与API
- [ ] 单Agent对话实现
- [ ] 大模型集成（OpenAI）
- [ ] 流式响应实现
- [ ] 前端聊天界面

#### 第7-8周：记忆系统
- [ ] 短期记忆实现
- [ ] 长期记忆实现
- [ ] 记忆检索功能
- [ ] 记忆管理API

#### 第9-10周：Skill系统基础
- [ ] Skill框架设计
- [ ] 预置Skill实现（天气、代码Review、PDF、Word）
- [ ] Skill执行引擎
- [ ] Skill管理API
- [ ] 前端Skill管理页面

#### 第11-12周：沙箱系统
- [ ] Daytona集成
- [ ] 沙箱执行功能
- [ ] 敏感操作确认
- [ ] 沙箱日志记录
- [ ] 资源限制配置

#### 第13-14周：飞书集成
- [ ] 飞书应用配置
- [ ] Webhook接收处理
- [ ] 消息发送功能
- [ ] 用户绑定功能
- [ ] 测试与调试

#### 第15-16周：CLI客户端
- [ ] CLI框架搭建
- [ ] Token认证
- [ ] 基本聊天功能
- [ ] 配置管理
- [ ] 帮助文档

#### 第17-18周：测试与优化
- [ ] 单元测试编写
- [ ] 集成测试编写
- [ ] 性能优化
- [ ] Bug修复
- [ ] 代码审查

#### 第19-20周：文档与部署
- [ ] API文档完善
- [ ] 用户文档编写
- [ ] 部署脚本编写
- [ ] 生产环境部署
- [ ] 监控配置

#### 第21-22周：验收与发布
- [ ] 功能验收测试
- [ ] 用户测试
- [ ] 问题修复
- [ ] 版本发布
- [ ] 后续规划

### 12.2 里程碑

| 里程碑 | 时间 | 交付物 |
|--------|------|--------|
| M1: 项目启动 | 第2周 | 项目脚手架、开发环境 |
| M2: 用户系统 | 第4周 | 用户注册登录、权限系统 |
| M3: 基础对话 | 第6周 | Agent对话、聊天界面 |
| M4: 记忆系统 | 第8周 | 记忆存储与检索 |
| M5: Skill系统 | 第10周 | 预置Skill、Skill管理 |
| M6: 沙箱系统 | 第12周 | 沙箱执行、敏感操作确认 |
| M7: 飞书集成 | 第14周 | 飞书消息收发 |
| M8: CLI客户端 | 第16周 | CLI聊天功能 |
| M9: 测试完成 | 第18周 | 测试用例、优化报告 |
| M10: MVP发布 | 第22周 | 完整系统、用户文档 |

### 12.3 技术难点预估

#### 12.3.1 高优先级
1. **Agent流式响应**：实现流畅的流式输出，处理网络中断
2. **沙箱安全**：确保沙箱环境安全，防止恶意代码
3. **记忆检索性能**：快速检索相关记忆，避免延迟
4. **并发处理**：处理多用户并发对话

#### 12.3.2 中优先级
1. **多Agent协同**：实现层级式Agent调度
2. **Skill Hub集成**：与官方Hub的交互
3. **飞书Webhook**：处理飞书的高并发消息
4. **大模型成本控制**：监控和控制API调用成本

#### 12.3.3 低优先级
1. **高级权限管理**：细粒度的RBAC
2. **数据分析**：用户行为分析
3. **插件系统**：可扩展的插件架构

### 12.4 风险管理

| 风险 | 影响 | 概率 | 应对措施 |
|------|------|------|----------|
| 大模型API不稳定 | 高 | 中 | 多模型支持，降级策略 |
| 沙箱环境问题 | 高 | 低 | 完善的错误处理，回退机制 |
| 开发进度延期 | 中 | 中 | 合理的任务分配，定期检查 |
| 第三方服务变更 | 中 | 低 | 抽象接口，便于切换 |
| 性能问题 | 中 | 中 | 性能测试，及时优化 |

---

## 附录

### A. 术语表

- **Agent**: 智能代理，基于大模型的对话代理
- **RAG**: 检索增强生成，结合向量检索和生成式AI
- **Skill**: 技能，Agent可执行的工具或功能
- **Sandbox**: 沙箱，隔离的代码执行环境
- **Daytona**: 开发环境管理工具，用于沙箱执行
- **LangChain**: 开源LLM应用开发框架
- **LangGraph**: LangChain的状态图框架，用于Agent编排
- **DeepAgents**: LangChain的Agent开发模式
- **Milvus**: 开源向量数据库
- **Elasticsearch**: 开源搜索引擎

### B. 参考资料

- [LangChain文档](https://docs.langchain.com/)
- [LangGraph文档](https://langchain-ai.github.io/langgraph/)
- [DeepAgents文档](https://docs.langchain.com/oss/python/deepagents/overview)
- [Daytona文档](https://docs.daytona.io/)
- [Milvus文档](https://milvus.io/docs)
- [FastAPI文档](https://fastapi.tiangolo.com/)
- [React文档](https://react.dev/)
- [飞书开放平台](https://open.feishu.cn/)

### C. 联系方式

- 项目地址：https://github.com/your-username/x-claw
- 问题反馈：GitHub Issues
- 技术讨论：GitHub Discussions

---

**文档版本**: v1.0  
**最后更新**: 2024-01-01  
**维护者**: X-Claw Team