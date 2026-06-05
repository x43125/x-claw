#!/bin/bash

echo "==================================="
echo "X-Claw 环境设置脚本"
echo "==================================="

# 检查conda是否安装
if ! command -v conda &> /dev/null; then
    echo "❌ Conda未安装，请先安装Miniconda或Anaconda"
    echo "下载地址: https://docs.conda.io/en/latest/miniconda.html"
    exit 1
fi

echo "✅ Conda已安装"

# 创建或更新conda环境
ENV_NAME="x-claw"
PYTHON_VERSION="3.10"

echo ""
echo "📦 检查Conda环境: $ENV_NAME"

if conda env list | grep -q "^${ENV_NAME} "; then
    echo "✅ 环境 $ENV_NAME 已存在"
else
    echo "🔧 创建新环境: $ENV_NAME (Python $PYTHON_VERSION)"
    conda create -n $ENV_NAME python=$PYTHON_VERSION -y
fi

# 激活环境
echo ""
echo "🔌 激活环境: $ENV_NAME"
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate $ENV_NAME

# 检查Python版本
echo ""
echo "🐍 Python版本:"
python --version

# 安装后端依赖
echo ""
echo "📦 安装后端Python依赖..."
cd backend

if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    echo "✅ 后端依赖安装完成"
else
    echo "❌ requirements.txt 文件不存在"
    exit 1
fi

cd ..

# 安装前端依赖
echo ""
echo "📦 安装前端Node.js依赖..."

# 检查Node.js是否安装
if ! command -v node &> /dev/null; then
    echo "❌ Node.js未安装，请先安装Node.js 18+"
    echo "下载地址: https://nodejs.org/"
    exit 1
fi

echo "✅ Node.js已安装"
node --version
npm --version

cd frontend

if [ -f "package.json" ]; then
    npm install
    echo "✅ 前端依赖安装完成"
else
    echo "❌ package.json 文件不存在"
    exit 1
fi

cd ..

# 启动Docker服务
echo ""
echo "🐳 启动Docker服务..."

# 检查Docker是否运行
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker未运行，请先启动Docker"
    exit 1
fi

echo "✅ Docker正在运行"

# 启动最小化Docker服务
echo ""
echo "🚀 启动最小化Docker服务 (MySQL, Redis, Daytona)..."
docker-compose -f docker-compose.minimal.yml up -d

# 等待服务启动
echo ""
echo "⏳ 等待服务启动..."
sleep 10

# 检查服务状态
echo ""
echo "📊 检查Docker服务状态..."
docker-compose -f docker-compose.minimal.yml ps

# 运行数据库迁移
echo ""
echo "🔄 运行数据库迁移..."
cd backend

# 更新.env文件
if [ ! -f ".env" ]; then
    echo "📝 创建.env文件..."
    cat > .env << EOF
# 数据库配置
DATABASE_URL=mysql+pymysql://xclaw:xclawpass@localhost:3306/xclaw
REDIS_URL=redis://localhost:6379/0

# JWT配置
SECRET_KEY=xclaw-mvp-secret-key-2024
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=120

# 大模型配置
DEFAULT_LLM_PROVIDER=openai
DEFAULT_LLM_MODEL=gpt-4
OPENAI_API_KEY=your-openai-api-key

# 沙箱配置
DAYTONA_API_BASE=http://localhost:3000
DAYTONA_API_KEY=daytona-test-key

# 飞书配置
FEISHU_APP_ID=your-app-id
FEISHU_APP_SECRET=your-app-secret
FEISHU_ENCRYPT_KEY=your-encrypt-key
FEISHU_VERIFICATION_TOKEN=your-token

# 向量数据库配置
MILVUS_HOST=localhost
MILVUS_PORT=19530
MILVUS_COLLECTION=xclaw_rag

# Elasticsearch配置
ES_HOST=localhost
ES_PORT=9200

# 日志配置
LOG_LEVEL=INFO
LOG_FILE=logs/app.log

# 文件上传配置
MAX_UPLOAD_SIZE=10485760
UPLOAD_DIR=uploads
EOF
    echo "✅ .env文件创建完成"
else
    echo "📝 检查.env文件配置..."
    # 检查数据库连接配置是否正确
    if ! grep -q "DATABASE_URL=mysql+pymysql://xclaw:xclawpass@localhost:3306/xclaw" .env; then
        echo "⚠️  检测到.env文件中的数据库配置不匹配，正在修正..."
        sed -i.bak 's|DATABASE_URL=mysql+pymysql://.*@.*|DATABASE_URL=mysql+pymysql://xclaw:xclawpass@localhost:3306/xclaw|g' .env
        echo "✅ 数据库配置已修正"
    fi
fi

# 更新alembic.ini文件
if [ ! -f "alembic.ini.bak" ]; then
    echo "📝 备份alembic.ini文件..."
    cp alembic.ini alembic.ini.bak
fi

# 检查alembic.ini中的数据库配置
if ! grep -q "sqlalchemy.url = mysql+pymysql://xclaw:xclawpass@localhost:3306/xclaw" alembic.ini; then
    echo "📝 修正alembic.ini中的数据库配置..."
    sed -i.bak 's|sqlalchemy.url = mysql+pymysql://.*|sqlalchemy.url = mysql+pymysql://xclaw:xclawpass@localhost:3306/xclaw|g' alembic.ini
    echo "✅ alembic.ini配置已修正"
fi

# 检查alembic是否安装
if ! command -v alembic &> /dev/null; then
    echo "❌ alembic未找到，正在重新安装..."
    pip install alembic sqlalchemy pymysql
    if [ $? -ne 0 ]; then
        echo "❌ alembic安装失败，请手动安装"
        echo "手动安装命令: pip install alembic sqlalchemy pymysql"
        exit 1
    fi
    echo "✅ alembic安装成功"
fi

# 运行数据库迁移
echo "🔄 运行Alembic数据库迁移..."
alembic upgrade head

if [ $? -eq 0 ]; then
    echo "✅ 数据库迁移完成"
else
    echo "❌ 数据库迁移失败，请检查数据库连接"
    echo ""
    echo "调试信息:"
    echo "1. 检查Docker服务状态: docker-compose -f ../docker-compose.minimal.yml ps"
    echo "2. 测试数据库连接: docker exec xclaw-mysql mysql -u xclaw -pxclawpass -e 'SELECT 1'"
    echo "3. 检查alembic配置: alembic current"
    exit 1
fi

cd ..

echo ""
echo "==================================="
echo "🎉 环境设置完成！"
echo "==================================="
echo ""
echo "📋 下一步操作："
echo ""
echo "1. 激活Conda环境:"
echo "   conda activate x-claw"
echo ""
echo "2. 启动后端服务:"
echo "   cd backend"
echo "   uvicorn app.main:app --reload --port 8000"
echo ""
echo "3. 在新终端启动前端服务:"
echo "   cd frontend"
echo "   npm run dev"
echo ""
echo "4. 访问应用:"
echo "   前端: http://localhost:3000"
echo "   后端API: http://localhost:8000"
echo "   API文档: http://localhost:8000/docs"
echo ""
echo "5. Docker服务状态:"
echo "   docker-compose -f docker-compose.minimal.yml ps"
echo ""
echo "6. 停止Docker服务:"
echo "   docker-compose -f docker-compose.minimal.yml down"
echo ""