#!/bin/bash

echo "==================================="
echo "X-Claw 启动脚本"
echo "==================================="

# 激活conda环境
echo "🔌 激活Conda环境: x-claw"
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate x-claw

if [ $? -ne 0 ]; then
    echo "❌ 无法激活环境，请先运行 setup.sh"
    exit 1
fi

# 检查Docker服务
echo ""
echo "🐳 检查Docker服务状态..."
if ! docker-compose -f docker-compose.minimal.yml ps > /dev/null 2>&1; then
    echo "⚠️  Docker服务未运行，正在启动..."
    docker-compose -f docker-compose.minimal.yml up -d
    echo "⏳ 等待服务启动..."
    sleep 10
fi

echo "✅ Docker服务运行中"

# 启动后端服务
echo ""
echo "🚀 启动后端服务..."
cd backend

# 检查数据库连接
echo "🔍 检查数据库连接..."
python -c "from app.core.database import engine; from sqlalchemy import text; conn = engine.connect(); conn.execute(text('SELECT 1')); conn.close(); print('✅ 数据库连接成功')"

if [ $? -ne 0 ]; then
    echo "❌ 数据库连接失败，请检查Docker服务"
    exit 1
fi

# 启动FastAPI服务
echo "🚀 启动FastAPI服务 (http://localhost:8000)..."
uvicorn app.main:app --reload --port 8000 &
BACKEND_PID=$!

cd ..

# 等待后端服务启动
echo "⏳ 等待后端服务启动..."
sleep 5

# 检查后端服务状态
echo ""
echo "🔍 检查后端服务状态..."
if curl -s http://localhost:8000/docs > /dev/null; then
    echo "✅ 后端服务启动成功"
    echo "📖 API文档: http://localhost:8000/docs"
else
    echo "❌ 后端服务启动失败"
    kill $BACKEND_PID 2>/dev/null
    exit 1
fi

echo ""
echo "==================================="
echo "🎉 后端服务已启动！"
echo "==================================="
echo ""
echo "📋 服务信息:"
echo "  - 后端API: http://localhost:8000"
echo "  - API文档: http://localhost:8000/docs"
echo "  - 数据库: MySQL (localhost:3306)"
echo "  - 缓存: Redis (localhost:6379)"
echo "  - 沙箱: Daytona (localhost:3000)"
echo ""
echo "📋 下一步操作:"
echo "1. 在新终端启动前端服务:"
echo "   cd frontend"
echo "   npm run dev"
echo ""
echo "2. 访问应用:"
echo "   前端: http://localhost:3000"
echo ""
echo "3. 测试API:"
echo "   curl http://localhost:8000/api/v1/auth/register -X POST -H 'Content-Type: application/json' -d '{\"username\":\"test\",\"email\":\"test@example.com\",\"password\":\"123456\"}'"
echo ""
echo "4. 停止服务:"
echo "   按 Ctrl+C 停止后端服务"
echo "   docker-compose -f docker-compose.minimal.yml down 停止Docker服务"
echo ""

# 保持脚本运行
wait $BACKEND_PID