import React, { useState, useEffect, useRef } from 'react'
import { Layout, Input, Button, message, List, Avatar, Modal, Select, Form } from 'antd'
import { SendOutlined, UserOutlined, RobotOutlined, SettingOutlined } from '@ant-design/icons'
import { useNavigate } from 'react-router-dom'
import { useAuthStore } from '../store/authStore'

const { Sider, Content, Header } = Layout
const { TextArea } = Input

interface Message {
  id: number
  role: 'user' | 'assistant'
  content: string
  timestamp: string
}

interface Conversation {
  id: number
  title: string
  created_at: string
}

const ChatPage: React.FC = () => {
  const navigate = useNavigate()
  const { user, isAuthenticated, logout } = useAuthStore()
  const messagesEndRef = useRef<HTMLDivElement>(null)
  const [messages, setMessages] = useState<Message[]>([])
  const [conversations, setConversations] = useState<Conversation[]>([])
  const [currentConversationId, setCurrentConversationId] = useState<number | null>(null)
  const [inputValue, setInputValue] = useState('')
  const [loading, setLoading] = useState(false)
  const [showSettings, setShowSettings] = useState(false)
  const [apiKey, setApiKey] = useState('')
  const [provider, setProvider] = useState('zhipu')
  const [model, setModel] = useState('glm-4')
  const [hasApiKey, setHasApiKey] = useState(false)
  const [form] = Form.useForm()

  useEffect(() => {
    if (!isAuthenticated) {
      navigate('/login')
    }
    loadConversations()
    checkApiKeyStatus()
  }, [isAuthenticated, navigate])

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  const loadConversations = async () => {
    try {
      const token = localStorage.getItem('token')
      if (!token) return

      const response = await fetch('http://localhost:8000/api/v1/conversations', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      })

      if (response.ok) {
        const data = await response.json()
        console.log('会话数据:', data)
        // 确保数据是数组
        if (Array.isArray(data)) {
          setConversations(data)
          
          if (data.length > 0 && !currentConversationId) {
            setCurrentConversationId(data[0].id)
            loadMessages(data[0].id)
          }
        } else {
          console.error('会话数据格式错误:', data)
          setConversations([])
        }
      }
    } catch (error) {
      console.error('加载会话列表失败:', error)
      setConversations([])
    }
  }

  const loadMessages = async (conversationId: number) => {
    try {
      const token = localStorage.getItem('token')
      if (!token) return

      const response = await fetch(`http://localhost:8000/api/v1/conversations/${conversationId}/messages`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      })

      if (response.ok) {
        const data = await response.json()
        console.log('消息数据:', data)
        // 确保数据是数组
        if (Array.isArray(data)) {
          const formattedMessages = data.map((msg: any) => ({
            id: msg.id,
            role: msg.role,
            content: msg.content,
            timestamp: msg.created_at
          }))
          setMessages(formattedMessages)
        } else {
          console.error('消息数据格式错误:', data)
          setMessages([])
        }
      }
    } catch (error) {
      console.error('加载消息失败:', error)
      setMessages([])
    }
  }

  const createNewConversation = async () => {
    try {
      const token = localStorage.getItem('token')
      if (!token) return

      const response = await fetch('http://localhost:8000/api/v1/conversations', {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          title: '新会话',
          agent_id: 1
        })
      })

      if (response.ok) {
        const newConversation = await response.json()
        setConversations(prev => [newConversation, ...prev])
        setCurrentConversationId(newConversation.id)
        setMessages([])
        return newConversation.id
      }
    } catch (error) {
      console.error('创建会话失败:', error)
      message.error('创建会话失败')
      return null
    }
  }

  const checkApiKeyStatus = async () => {
    try {
      const token = localStorage.getItem('token')
      if (!token) return

      const response = await fetch(`http://localhost:8000/api/v1/auth/api-key?provider=${provider}`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      })

      if (response.ok) {
        const data = await response.json()
        setHasApiKey(data.has_key)
        if (data.has_key) {
          setApiKey('***' + data.api_key.slice(-4))
        }
      }
    } catch (error) {
      console.error('检查API Key状态失败:', error)
    }
  }

  const handleSend = async () => {
    if (!inputValue.trim()) return

    if (!hasApiKey) {
      message.warning('请先配置API Key')
      setShowSettings(true)
      return
    }

    // 如果没有当前会话，创建一个新会话
    let conversationId = currentConversationId
    if (!conversationId) {
      conversationId = await createNewConversation()
      if (!conversationId) return
    }

    // 添加用户消息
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
      const token = localStorage.getItem('token')
      if (!token) return

      // 从localStorage获取完整的API key
      const storedApiKey = localStorage.getItem('apiKey')
      if (!storedApiKey) {
        message.error('API Key未找到，请重新配置')
        setShowSettings(true)
        setLoading(false)
        return
      }

      const response = await fetch(`http://localhost:8000/api/v1/conversations/${conversationId}/messages`, {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          content: inputValue,
          message_type: 'text',
          api_key: storedApiKey,
          provider: provider,
          model: model
        })
      })

      if (response.ok) {
        const data = await response.json()
        
        // 添加AI回复
        const assistantMessage: Message = {
          id: data.assistant_message.id,
          role: 'assistant',
          content: data.assistant_message.content,
          timestamp: data.assistant_message.created_at
        }
        
        setMessages(prev => [...prev, assistantMessage])
      } else {
        const errorData = await response.json()
        message.error(errorData.detail || '发送消息失败')
      }
    } catch (error) {
      console.error('发送消息失败:', error)
      message.error('发送消息失败')
    } finally {
      setLoading(false)
    }
  }

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  const handleSaveApiKey = async () => {
    try {
      const token = localStorage.getItem('token')
      if (!token) return

      const response = await fetch('http://localhost:8000/api/v1/auth/api-key', {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          provider: provider,
          api_key: apiKey,
          model: model
        })
      })

      if (response.ok) {
        localStorage.setItem('apiKey', apiKey)
        setHasApiKey(true)
        setApiKey('***' + apiKey.slice(-4))
        message.success('API Key保存成功')
        setShowSettings(false)
      } else {
        const errorData = await response.json()
        message.error(errorData.detail || '保存API Key失败')
      }
    } catch (error) {
      console.error('保存API Key失败:', error)
      message.error('保存API Key失败')
    }
  }

  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Sider width={250} style={{ background: '#fff', borderRight: '1px solid #f0f0f0' }}>
        <div style={{ padding: '20px', borderBottom: '1px solid #f0f0f0' }}>
          <Button 
            type="primary" 
            block 
            onClick={() => {
              createNewConversation()
            }}
          >
            + 新建会话
          </Button>
        </div>
        <div style={{ padding: '10px', overflowY: 'auto', maxHeight: 'calc(100vh - 80px)' }}>
          {conversations.length === 0 ? (
            <p style={{ color: '#999', textAlign: 'center' }}>暂无会话</p>
          ) : (
            <List
              dataSource={conversations}
              renderItem={(conv) => (
                <div
                  onClick={() => {
                    setCurrentConversationId(conv.id)
                    loadMessages(conv.id)
                  }}
                  style={{
                    padding: '12px',
                    cursor: 'pointer',
                    borderRadius: '6px',
                    marginBottom: '8px',
                    background: currentConversationId === conv.id ? '#e6f7ff' : 'transparent',
                    border: currentConversationId === conv.id ? '1px solid #91d5ff' : '1px solid transparent',
                    transition: 'all 0.2s'
                  }}
                >
                  <div style={{ fontWeight: 'bold', marginBottom: '4px' }}>
                    {conv.title}
                  </div>
                  <div style={{ fontSize: '12px', color: '#999' }}>
                    {new Date(conv.created_at).toLocaleString()}
                  </div>
                </div>
              )}
            />
          )}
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
            <Button 
              icon={<SettingOutlined />} 
              onClick={() => setShowSettings(true)}
            >
              API Key设置
            </Button>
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
            marginBottom: '20px',
            display: 'flex',
            flexDirection: 'column'
          }}>
            {messages.length === 0 ? (
              <div style={{
                textAlign: 'center',
                color: '#999',
                marginTop: '100px',
                flex: 1,
                display: 'flex',
                flexDirection: 'column',
                justifyContent: 'center',
                alignItems: 'center'
              }}>
                <RobotOutlined style={{ fontSize: '64px', marginBottom: '20px', color: '#1890ff' }} />
                <p style={{ fontSize: '16px', fontWeight: 'bold' }}>开始新的对话</p>
                <p>X-Claw个人助理系统 - 智谱AI集成</p>
                {!hasApiKey && (
                  <p style={{ color: '#ff4d4f', marginTop: '20px' }}>
                    请先配置API Key才能开始对话
                  </p>
                )}
              </div>
            ) : (
              <>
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
                            wordBreak: 'break-word',
                            boxShadow: '0 2px 8px rgba(0,0,0,0.1)'
                          }}
                        >
                          {msg.content}
                        </div>
                      </div>
                    </List.Item>
                  )}
                />
                {loading && (
                  <div style={{
                    display: 'flex',
                    alignItems: 'flex-start',
                    gap: '10px',
                    maxWidth: '70%',
                    padding: '20px'
                  }}>
                    <Avatar icon={<RobotOutlined />} style={{ backgroundColor: '#52c41a' }} />
                    <div style={{
                      padding: '12px',
                      borderRadius: '8px',
                      background: '#fff',
                      boxShadow: '0 2px 8px rgba(0,0,0,0.1)'
                    }}>
                      正在思考...
                    </div>
                  </div>
                )}
                <div ref={messagesEndRef} />
              </>
            )}
          </div>
          
          <div style={{ display: 'flex', gap: '10px' }}>
            <Input
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onPressEnter={handleSend}
              placeholder={hasApiKey ? "输入消息..." : "请先配置API Key"}
              disabled={loading || !hasApiKey}
              size="large"
            />
            <Button
              type="primary"
              icon={<SendOutlined />}
              onClick={handleSend}
              loading={loading}
              disabled={!hasApiKey}
              size="large"
            >
              发送
            </Button>
          </div>
        </Content>
      </Layout>
      
      <Modal
        title="API Key设置"
        open={showSettings}
        onCancel={() => setShowSettings(false)}
        footer={[
          <Button key="cancel" onClick={() => setShowSettings(false)}>
            取消
          </Button>,
          <Button key="submit" type="primary" onClick={handleSaveApiKey}>
            保存
          </Button>
        ]}
      >
        <Form form={form} layout="vertical">
          <Form.Item label="AI提供商">
            <Select 
              value={provider} 
              onChange={(value) => {
                setProvider(value)
                setModel(value === 'zhipu' ? 'glm-4' : 'gpt-4')
              }}
            >
              <Select.Option value="zhipu">智谱AI (ZhipuAI)</Select.Option>
              <Select.Option value="openai">OpenAI</Select.Option>
            </Select>
          </Form.Item>
          
          <Form.Item label="模型">
            <Input 
              value={model} 
              onChange={(e) => setModel(e.target.value)}
              placeholder="模型名称"
            />
          </Form.Item>
          
          <Form.Item label="API Key">
            <Input.Password
              value={apiKey}
              onChange={(e) => setApiKey(e.target.value)}
              placeholder="请输入您的API Key"
              prefix={<SettingOutlined />}
            />
          </Form.Item>
          
          {provider === 'zhipu' && (
            <div style={{ fontSize: '12px', color: '#999', marginTop: '10px' }}>
              <p>智谱AI API Key获取地址：</p>
              <a href="https://open.bigmodel.cn/usercenter/apikeys" target="_blank" rel="noopener noreferrer">
                https://open.bigmodel.cn/usercenter/apikeys
              </a>
            </div>
          )}
          
          {provider === 'openai' && (
            <div style={{ fontSize: '12px', color: '#999', marginTop: '10px' }}>
              <p>OpenAI API Key获取地址：</p>
              <a href="https://platform.openai.com/api-keys" target="_blank" rel="noopener noreferrer">
                https://platform.openai.com/api-keys
              </a>
            </div>
          )}
        </Form>
      </Modal>
    </Layout>
  )
}

export default ChatPage