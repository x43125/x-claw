# X-Claw 最小化测试指南

## 🎯 测试目标

本指南帮助你快速设置环境并进行X-Claw系统的最小化测试，验证核心功能是否正常工作。

## 📋 前置要求

### 必需软件
- **Conda**: Miniconda或Anaconda
- **Docker**: 用于运行MySQL、Redis等外部服务
- **Node.js**: 18+版本

### 可选软件
- **Daytona**: 开发环境管理工具（沙箱功能，需要单独安装）

### 检查环境
```bash
# 检查conda是否安装
conda --version

# 检查Docker是否运行
docker info

# 检查Node.js版本
node --version
npm --version
```

## 🚀 快速开始

### 第一步：环境设置

运行自动化设置脚本：

```bash
./setup.sh
```

这个脚本会自动：
1. ✅ 检查并创建Conda环境 `x-claw`
2. ✅ 安装Python依赖
3. ✅ 安装Node.js依赖
4. ✅ 启动Docker服务（MySQL、Redis）
5. ✅ 运行数据库迁移
6. ✅ 配置环境变量

### 第二步：启动服务

运行启动脚本：

```bash
./start.sh
```

这个脚本会：
1. ✅ 激活Conda环境
2. ✅ 检查并启动Docker服务
3. ✅ 验证数据库连接
4. ✅ 启动FastAPI后端服务

### 第三步：启动前端

在新的终端窗口中：

```bash
cd frontend
npm run dev
```

## 🧪 测试功能

### 1. 健康检查

```bash
# 检查后端API
curl http://localhost:8000/docs

# 检查Docker服务状态
docker-compose -f docker-compose.minimal.yml ps

# 检查数据库连接
docker exec xclaw-mysql mysql -u xclaw -pxclawpass -e "SELECT 1"
```

### 2. 用户注册测试

```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "password123"
  }'
```

**预期响应：**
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

### 3. 用户登录测试

```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "password123"
  }'
```

### 4. 认证测试

```bash
# 使用返回的token进行认证请求
TOKEN="your_access_token_here"

curl -X GET http://localhost:8000/api/v1/users/me \
  -H "Authorization: Bearer $TOKEN"
```

### 5. 前端界面测试

1. 打开浏览器访问：http://localhost:3000
2. 应该看到登录页面
3. 点击"注册"标签
4. 填写注册信息：
   - 用户名：testuser
   - 邮箱：test@example.com  
   - 密码：password123
5. 点击"注册"按钮
6. 注册成功后会自动跳转到聊天界面

## 🔍 故障排查

### 问题1：Conda环境不存在

**错误信息：** `CondaEnvironmentError: Environment 'x-claw' does not exist.`

**解决方案：**
```bash
# 重新运行设置脚本
./setup.sh
```

### 问题2：Docker服务未启动

**错误信息：** `Cannot connect to the Docker daemon`

**解决方案：**
```bash
# 启动Docker
open -a Docker

# 等待Docker启动后再次尝试
docker-compose -f docker-compose.minimal.yml up -d
```

### 问题3：数据库连接失败

**错误信息：** `Can't connect to MySQL server`

**解决方案：**
```bash
# 检查MySQL容器状态
docker-compose -f docker-compose.minimal.yml ps mysql

# 查看MySQL日志
docker logs xclaw-mysql

# 重启MySQL
docker-compose -f docker-compose.minimal.yml restart mysql
```

### 问题4：端口被占用

**错误信息：** `Address already in use`

**解决方案：**
```bash
# 检查端口占用
lsof -i :8000  # 后端端口
lsof -i :3000  # 前端端口
lsof -i :3306  # MySQL端口

# 停止占用端口的进程或修改配置文件中的端口
```

### 问题5：Python依赖安装失败

**错误信息：** `No matching distribution found`

**解决方案：**
```bash
# 升级pip
pip install --upgrade pip

# 重新安装依赖
cd backend
pip install -r requirements.txt
```

## 📊 测试检查清单

完成以下检查项确保系统运行正常：

### 基础环境
- [ ] Conda环境 `x-claw` 已创建
- [ ] Python 3.10+ 已安装
- [ ] Node.js 18+ 已安装
- [ ] Docker 正在运行

### Docker服务
- [ ] MySQL容器运行正常
- [ ] Redis容器运行正常

### 数据库
- [ ] 数据库迁移已执行
- [ ] 数据表创建成功
- [ ] 可以连接到数据库

### 后端服务
- [ ] FastAPI服务启动成功
- [ ] API文档可访问
- [ ] 用户注册功能正常
- [ ] 用户登录功能正常
- [ ] JWT认证功能正常

### 前端服务
- [ ] 前端开发服务器启动成功
- [ ] 登录页面正常显示
- [ ] 注册功能正常工作
- [ ] 聊天界面正常显示

## 🎯 成功标准

当以下所有功能都正常工作时，最小化测试即算通过：

1. ✅ 可以成功注册新用户
2. ✅ 可以成功登录系统
3. ✅ 可以访问API文档
4. ✅ 前端界面正常显示
5. ✅ JWT Token认证正常工作
6. ✅ 数据库连接稳定

## 📝 测试结果记录

### 测试日期：____年____月____日

#### 环境信息
- Python版本：____
- Node.js版本：____
- Docker版本：____
- 操作系统：____

#### 测试结果
- 用户注册：[ ] 成功 [ ] 失败
- 用户登录：[ ] 成功 [ ] 失败
- JWT认证：[ ] 成功 [ ] 失败
- 前端界面：[ ] 成功 [ ] 失败
- 数据库连接：[ ] 成功 [ ] 失败

#### 发现问题
1. ________________
2. ________________
3. ________________

## 🚀 下一步

最小化测试通过后，可以：

1. **配置大模型API**：在 `backend/.env` 中配置OpenAI API Key
2. **测试对话功能**：在聊天界面发送消息测试AI响应
3. **探索更多功能**：查看API文档了解其他可用接口
4. **代码开发**：开始添加新的功能和改进

5. **(可选) 配置Daytona沙箱功能**：
```bash
curl -fsSL https://download.daytona.io/daytona/install.sh | bash
daytona server
```

## 📞 获取帮助

如果遇到问题：
1. 查看错误日志：`backend/logs/app.log`
2. 检查Docker日志：`docker-compose -f docker-compose.minimal.yml logs`
3. 查看项目文档：`docs/mvp-summary.md`
4. 查看设计文档：`docs/design.md`

## 🎉 测试完成

恭喜！你已经成功完成了X-Claw系统的最小化测试。现在系统已经准备好进行进一步的开发和测试了。

---

**提示**：如果测试失败，请仔细阅读错误信息，按照故障排查步骤逐一解决问题。大多数问题都与环境配置或服务启动顺序有关。