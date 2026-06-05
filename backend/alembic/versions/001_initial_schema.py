"""Initial schema

Revision ID: 001
Revises: 
Create Date: 2024-06-04 23:06:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision = '001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # MySQL ENUM类型直接在列定义中创建，不需要单独的CREATE TYPE语句
    
    # 创建users表
    op.create_table(
        'users',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False, comment='用户ID'),
        sa.Column('username', sa.String(length=50), nullable=False, comment='用户名'),
        sa.Column('email', sa.String(length=100), nullable=False, comment='邮箱'),
        sa.Column('password_hash', sa.String(length=255), nullable=False, comment='密码哈希'),
        sa.Column('role', mysql.ENUM('admin', 'user', name='user_role_enum'), nullable=False, comment='角色'),
        sa.Column('status', mysql.ENUM('active', 'inactive', 'suspended', name='user_status_enum'), nullable=False, comment='状态'),
        sa.Column('created_at', sa.DateTime(), nullable=False, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(), nullable=False, comment='更新时间'),
        sa.Column('last_login_at', sa.DateTime(), nullable=True, comment='最后登录时间'),
        sa.PrimaryKeyConstraint('id'),
        comment='用户表'
    )
    op.create_index('idx_username', 'users', ['username'])
    op.create_index('idx_email', 'users', ['email'])
    op.create_index('idx_role', 'users', ['role'])
    
    # 创建agents表
    op.create_table(
        'agents',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False, comment='Agent ID'),
        sa.Column('user_id', sa.BigInteger(), nullable=False, comment='创建者ID'),
        sa.Column('name', sa.String(length=100), nullable=False, comment='Agent名称'),
        sa.Column('description', sa.String(length=500), nullable=True, comment='Agent描述'),
        sa.Column('type', mysql.ENUM('general', 'assistant', 'specialist', 'tool', name='agent_type_enum'), nullable=False, comment='Agent类型'),
        sa.Column('parent_id', sa.BigInteger(), nullable=True, comment='父Agent ID（层级式）'),
        sa.Column('system_prompt', sa.String(length=2000), nullable=True, comment='系统提示词'),
        sa.Column('config', sa.JSON(), nullable=True, comment='Agent配置（温度、最大token等）'),
        sa.Column('skills', sa.JSON(), nullable=True, comment='关联的Skill列表'),
        sa.Column('is_public', sa.Boolean(), nullable=False, comment='是否公开'),
        sa.Column('status', mysql.ENUM('active', 'inactive', name='agent_status_enum'), nullable=False, comment='状态'),
        sa.Column('created_at', sa.DateTime(), nullable=False, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(), nullable=False, comment='更新时间'),
        sa.ForeignKeyConstraint(['parent_id'], ['agents.id'], name=op.f('fk_agents_parent_id_agents')),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], name=op.f('fk_agents_user_id_users'), ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        comment='Agent表'
    )
    op.create_index('idx_agents_user_id', 'agents', ['user_id'])
    op.create_index('idx_agents_parent_id', 'agents', ['parent_id'])
    op.create_index('idx_agents_type', 'agents', ['type'])
    op.create_index('idx_agents_status', 'agents', ['status'])
    
    # 创建conversations表
    op.create_table(
        'conversations',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False, comment='会话ID'),
        sa.Column('user_id', sa.BigInteger(), nullable=False, comment='用户ID'),
        sa.Column('agent_id', sa.BigInteger(), nullable=True, comment='关联的Agent ID'),
        sa.Column('title', sa.String(length=255), nullable=False, comment='对话标题'),
        sa.Column('status', mysql.ENUM('active', 'archived', 'deleted', name='conversation_status_enum'), nullable=False, comment='状态'),
        sa.Column('context_rounds', sa.Integer(), nullable=False, comment='上下文轮数'),
        sa.Column('meta_data', sa.JSON(), nullable=True, comment='元数据'),
        sa.Column('created_at', sa.DateTime(), nullable=False, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(), nullable=False, comment='更新时间'),
        sa.ForeignKeyConstraint(['agent_id'], ['agents.id'], name=op.f('fk_conversations_agent_id_agents'), ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], name=op.f('fk_conversations_user_id_users'), ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        comment='会话表'
    )
    op.create_index('idx_conversations_user_id', 'conversations', ['user_id'])
    op.create_index('idx_conversations_status', 'conversations', ['status'])
    op.create_index('idx_conversations_created_at', 'conversations', ['created_at'])
    
    # 创建messages表
    op.create_table(
        'messages',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False, comment='消息ID'),
        sa.Column('conversation_id', sa.BigInteger(), nullable=False, comment='会话ID'),
        sa.Column('role', mysql.ENUM('user', 'assistant', 'system', name='message_role_enum'), nullable=False, comment='角色'),
        sa.Column('content', sa.Text(), nullable=False, comment='消息内容'),
        sa.Column('message_type', mysql.ENUM('text', 'image', 'file', 'code', 'system', name='message_type_enum'), nullable=False, comment='消息类型'),
        sa.Column('meta_data', sa.JSON(), nullable=True, comment='元数据（token使用量等）'),
        sa.Column('created_at', sa.DateTime(), nullable=False, comment='创建时间'),
        sa.ForeignKeyConstraint(['conversation_id'], ['conversations.id'], name=op.f('fk_messages_conversation_id_conversations'), ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        comment='消息表'
    )
    op.create_index('idx_messages_conversation_id', 'messages', ['conversation_id'])
    op.create_index('idx_messages_created_at', 'messages', ['created_at'])


def downgrade() -> None:
    # MySQL ENUM类型会随着表删除自动删除，不需要单独的DROP语句
    
    # 删除表
    op.drop_index('idx_messages_created_at', 'messages')
    op.drop_index('idx_messages_conversation_id', 'messages')
    op.drop_table('messages')
    
    op.drop_index('idx_conversations_created_at', 'conversations')
    op.drop_index('idx_conversations_status', 'conversations')
    op.drop_index('idx_conversations_user_id', 'conversations')
    op.drop_table('conversations')
    
    op.drop_index('idx_agents_status', 'agents')
    op.drop_index('idx_agents_type', 'agents')
    op.drop_index('idx_agents_parent_id', 'agents')
    op.drop_index('idx_agents_user_id', 'agents')
    op.drop_table('agents')
    
    op.drop_index('idx_role', 'users')
    op.drop_index('idx_email', 'users')
    op.drop_index('idx_username', 'users')
    op.drop_table('users')
