# X-Claw MVP 环境设置手动指南

由于遇到了依赖冲突问题，请按照以下手动步骤完成环境设置。

## 🎯 环境问题总结

1. **Daytona使用方式错误** - 已修正：Daytona是宿主机工具，不在Docker中运行
2. **数据库连接配置不匹配** - 已修正：统一使用xclaw用户
3. **Python依赖版本冲突** - 解决方案：使用MVP简化依赖文件

## 📋 手动设置步骤

### 1. 激活Conda环境

```bash
conda activate x-claw
```

验证环境：
```bash
python --version  # 应该显示 Python 3.10.x
which python      # 应该显示 /Users/wangxiang/miniconda3/envs/x-claw/bin/python
```

### 2. 安装MVP简化依赖

```bash
cd backend
pip install -r requirements-mvp.txt
```

如果安装成功，会看到：
```
Successfully installed [包名列表]
```

### 3. 启动Docker服务

```bash
cd ..
docker-compose -f docker-compose.minimal.yml up -d
```

等待10秒让服务启动：
```bash
sleep 10
```

检查服务状态：
```bash
docker-compose -f docker-compose.minimal.yml ps
```

应该看到MySQL和Redis都是"Up"状态。

### 4. 测试数据库连接

```bash
docker exec xclaw-mysql mysql -u xclaw -pxclawpass -e "SELECT 1"
```

如果成功，会显示：
```
+---+
| 1 |
+---+
| 1 |
+---+
```

### 5. 运行数据库迁移

```bash
cd backend
alembic upgrade head
```

如果成功，会显示：
```
Running upgrade -> 001_initial_schema
```

### 6. 验证安装

检查alembic版本：
```bash
alembic current
```

应该显示：
```
Current revision(s): 001
```

### 7. 启动后端服务

```bash
uvicorn app.main:app --reload --port 8000
```

如果成功，会看到：
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [xxxxx] using StatReload
INFO:     Started server process [xxxxx]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### 8. 在新终端启动前端

打开新的终端窗口：

```bash
cd x-claw
cd frontend
npm run dev
```

如果成功，会看到：
```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
```

## 🧪 测试功能

### 1. 访问API文档

在浏览器打开：http://localhost:8000/docs

应该看到Swagger UI界面。

### 2. 测试用户注册

在终端执行：
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "password123"
  }'
```

预期响应：
```json
{
  "access_token": "eyJ...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "username": "testuser",
    "email": "test@example.com",
    "role": "user"
  }
}
```

### 3. 测试前端界面

在浏览器打开：http://localhost:3000

应该看到登录页面。

## 🛠️ 故障排查

### 问题1：Conda环境未激活

**症状**：`which python` 显示 `/Users/wangxiang/miniconda3/bin/python`

**解决**：
```bash
conda activate x-claw
which python  # 应该显示 /Users/wangxiang/miniconda3/envs/x-claw/bin/python
```

### 问题2：依赖安装失败

**症状**：`pip install` 报错

**解决**：
```bash
pip install --upgrade pip
pip install -r requirements-mvp.txt
```

### 问题3：数据库迁移失败

**症状**：`alembic upgrade head` 报错

**检查**：
```bash
# 检查数据库连接
docker exec xclaw-mysql mysql -u xclaw -pxclawpass -e "SELECT 1"

# 检查alembic配置
alembic current
```

### 问题4：后端启动失败

**症状**：`uvicorn app.main:app` 报错

**检查**：
```bash
# 检查数据库连接
docker exec xclaw-mysql mysql -u xclaw -pxclawpass -e "SELECT 1"

# 检查Redis连接
docker exec xclaw-redis redis-cli ping

# 查看详细错误
uvicorn app.main:app --reload --port 8000 --log-level debug
```

### 问题5：前端无法连接后端

**症状**：浏览器控制台显示连接错误

**检查**：
1. 确保后端服务正在运行（http://localhost:8000）
2. 检查CORS配置
3. 查看浏览器控制台的错误信息

## 📊 系统架构说明

### Docker服务

- **MySQL 8.0**: 主数据库，端口3306
  - 数据库名：xclaw
  - 用户名：xclaw
  - 密码：xclawpass
  - Root密码：rootpass

- **Redis 7.0**: 缓存和会话存储，端口6379

### 后端服务

- **FastAPI**: Web框架，端口8000
- **SQLAlchemy**: ORM
- **Alembic**: 数据库迁移
- **PyJWT**: JWT认证

### 前端服务

- **React 18**: 前端框架
- **TypeScript**: 类型安全
- **Vite**: 构建工具
- **Axios**: HTTP客户端
- **Zustand**: 状态管理

## 🎯 MVP功能范围

当前MVP包含：

1. ✅ 用户注册/登录
2. ✅ JWT Token认证
3. ✅ 数据库模型（用户、会话、消息、Agent）
4. ✅ 基础API接口
5. ✅ 前端登录和聊天界面
6. ✅ Docker容器化

MVP暂不包含：

- ❌ 大模型对话功能
- ❌ RAG功能
- ❌ Skill系统
- ❌ 沙箱执行
- ❌ 第三方集成

## 🚀 下一步开发

完成MVP测试后，可以开始开发：

1. **第三阶段：核心对话功能**
   - 大模型适配器
   - 会话管理
   - 流式响应

2. **第四阶段：Skill系统**
   - Skill基础框架
   - 预置Skill实现
   - Skill执行引擎

3. **第五阶段：沙箱和集成**
   - Daytona沙箱集成
   - 敏感操作确认
   - 飞书集成

## 📞 获取帮助

如果遇到问题：

1. 查看后端日志：检查uvicorn输出
2. 查看Docker日志：`docker-compose -f docker-compose.minimal.yml logs`
3. 检查数据库：`docker exec -it xclaw-mysql mysql -u xclaw -pxclawpass xclaw`
4. 查看文档：`docs/mvp-summary.md`、`docs/design.md`

## 🎉 成功标志

当以下所有功能都正常时，环境设置成功：

1. ✅ Conda环境x-claw正确激活
2. ✅ Docker服务（MySQL、Redis）正常运行
3. ✅ Python依赖安装成功
4. ✅ 数据库迁移成功
5. ✅ 后端服务启动成功（http://localhost:8000）
6. ✅ API文档可访问（http://localhost:8000/docs）
7. ✅ 前端服务启动成功（http://localhost:3000）
8. ✅ 用户注册功能正常
9. ✅ 用户登录功能正常
10. ✅ JWT Token认证正常

祝您设置顺利！🚀