import React, { useState } from 'react'
import { Layout, Input, Button, message, List, Avatar } from 'antd'
import { SendOutlined, UserOutlined, RobotOutlined } from '@ant-design/icons'
import { useNavigate } from 'react-router-dom'
import { useAuthStore } from '../store/authStore'

const { Sider, Content, Header } = Layout

interface Message {
  id: number
  role: 'user' | 'assistant'
  content: string
  timestamp: string
}

const ChatPage: React.FC = () => {
  const navigate = useNavigate()
  const { user, isAuthenticated, logout } = useAuthStore()
  const [messages, setMessages] = useState<Message[]>([])
  const [inputValue, setInputValue] = useState('')
  const [loading, setLoading] = useState(false)

  React.useEffect(() => {
    if (!isAuthenticated) {
      navigate('/login')
    }
  }, [isAuthenticated, navigate])

  const handleSend = async () => {
    if (!inputValue.trim()) return

    const userMessage: Message = {
      id: Date.now(),
      role: 'user',
      content: inputValue,
      timestamp: new Date().toISOString()
    }

    setMessages(prev => [...prev, userMessage])
    setInputValue('')
    setLoading(true)

    try {
      // TODO: 调用后端API发送消息
      // 模拟AI响应
      setTimeout(() => {
        const assistantMessage: Message = {
          id: Date.now() + 1,
          role: 'assistant',
          content: '这是一个AI回复示例。MVP版本中，这个功能需要连接到后端API来实现真正的对话功能。',
          timestamp: new Date().toISOString()
        }
        setMessages(prev => [...prev, assistantMessage])
        setLoading(false)
      }, 1000)
    } catch (error) {
      message.error('发送消息失败')
      setLoading(false)
    }
  }

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Sider width={200} style={{ background: '#fff' }}>
        <div style={{ padding: '20px', borderBottom: '1px solid #f0f0f0' }}>
          <h3>会话列表</h3>
        </div>
        <div style={{ padding: '10px' }}>
          <p style={{ color: '#999', textAlign: 'center' }}>暂无会话</p>
        </div>
      </Sider>
      
      <Layout>
        <Header style={{ 
          background: '#fff', 
          padding: '0 20px',
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          borderBottom: '1px solid #f0f0f0'
        }}>
          <div style={{ fontSize: '18px', fontWeight: 'bold' }}>
            X-Claw 个人助理
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: '15px' }}>
            <span>欢迎，{user?.username}</span>
            <Button onClick={handleLogout}>退出登录</Button>
          </div>
        </Header>
        
        <Content style={{ padding: '20px', display: 'flex', flexDirection: 'column' }}>
          <div style={{
            flex: 1,
            overflowY: 'auto',
            padding: '20px',
            background: '#f5f5f5',
            borderRadius: '8px',
            marginBottom: '20px'
          }}>
            {messages.length === 0 ? (
              <div style={{
                textAlign: 'center',
                color: '#999',
                marginTop: '100px'
              }}>
                <RobotOutlined style={{ fontSize: '64px', marginBottom: '20px' }} />
                <p>开始新的对话</p>
                <p>MVP版本 - X-Claw个人助理系统</p>
              </div>
            ) : (
              <List
                dataSource={messages}
                renderItem={(msg) => (
                  <List.Item
                    style={{
                      justifyContent: msg.role === 'user' ? 'flex-end' : 'flex-start',
                      padding: '10px 0',
                      background: 'transparent',
                      border: 'none'
                    }}
                  >
                    <div style={{
                      display: 'flex',
                      alignItems: 'flex-start',
                      gap: '10px',
                      maxWidth: '70%',
                      flexDirection: msg.role === 'user' ? 'row-reverse' : 'row'
                    }}>
                      <Avatar
                        icon={msg.role === 'user' ? <UserOutlined /> : <RobotOutlined />}
                        style={{
                          backgroundColor: msg.role === 'user' ? '#1890ff' : '#52c41a'
                        }}
                      />
                      <div
                        style={{
                          padding: '12px',
                          borderRadius: '8px',
                          background: msg.role === 'user' ? '#1890ff' : '#fff',
                          color: msg.role === 'user' ? '#fff' : '#333',
                          wordBreak: 'break-word'
                        }}
                      >
                        {msg.content}
                      </div>
                    </div>
                  </List.Item>
                )}
              />
            )}
          </div>
          
          <div style={{ display: 'flex', gap: '10px' }}>
            <Input
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onPressEnter={handleSend}
              placeholder="输入消息..."
              disabled={loading}
              size="large"
            />
            <Button
              type="primary"
              icon={<SendOutlined />}
              onClick={handleSend}
              loading={loading}
              size="large"
            >
              发送
            </Button>
          </div>
        </Content>
      </Layout>
    </Layout>
  )
}

export default ChatPage