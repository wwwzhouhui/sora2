中文 ｜ [English](./README.md)

[项目源码地址](https://github.com/wwwzhouhui/sora2)

# Sora2 文生视频/图生视频 Dify 插件

## 📖 项目概述

这是一个基于聚芯映画 (JXINCM) Sora-2 API 的综合性 Dify 插件，支持文本生成视频和图片生成视频两种模式。可以通过文本描述生成高质量视频，或者基于图片URL生成动画视频，并提供实时进度追踪。插件支持横竖屏、水印控制、多模型选择等丰富功能。

## ✨ 核心功能

- 🎬 **双模式视频生成**: 支持文生视频和图生视频两种模式
- 📸 **多图片支持**: 图生视频模式支持输入多个图片URL
- 🔄 **智能模式切换**: 根据是否提供图片URL自动切换生成模式
- 📐 **多种视频方向**: 支持横屏 (landscape) 和竖屏 (portrait) 视频格式
- 🎯 **高质量输出**: 基于聚芯映画 Sora-2 和 Sora-2-Pro 双模型
- 🔗 **完整结果返回**: 返回视频地址、缩略图和GIF预览
- 🔄 **实时进度追踪**: 显示从排队到完成的全过程状态
- 🛡️ **完善错误处理**: 友好的错误提示和解决方案
- 🌐 **双语支持**: 支持中英文界面和提示信息

## 🏗️ 项目架构

```
jxincm_sora2/
├── manifest.yaml              # 插件清单文件
├── main.py                   # 插件入口
├── requirements.txt          # Python 依赖
├── README.md                # 英文文档
├── README_CN.md             # 中文文档
├── PRIVACY.md               # 隐私政策
├── icon.svg                 # 插件图标
├── provider/                # 服务提供商配置
│   ├── jxincm.yaml          # 聚芯映画 provider 配置
│   └── jxincm_provider.py   # Provider 实现
└── tools/                   # 工具实现
    ├── text2video.yaml     # 视频生成工具配置
    └── text2video.py       # 视频生成工具实现
```

## 🚀 快速开始

### 1. 获取聚芯映画 API Key

1. 访问 [聚芯映画官方网站](https://api.jxincm.cn/)
2. 注册并登录账户
3. 获取您的 API Key

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 在 Dify 中安装插件

1. 将插件文件夹上传到 Dify 插件目录
2. 在 Dify 管理界面启用插件
3. 配置聚芯映画 API Key

## 🔧 使用方法

### 基本用法

1. 在 Dify 工作流中添加 "Sora2 Video Tools" 工具

2. 配置  API Key

   ![img](https://mypicture-1258720957.cos.ap-nanjing.myqcloud.com/Obsidian/QQ_1762004619048.png)

![img](https://mypicture-1258720957.cos.ap-nanjing.myqcloud.com/Obsidian/QQ_1762004668206.png)

  工作流

![image-20251101214604814](https://mypicture-1258720957.cos.ap-nanjing.myqcloud.com/Obsidian/image-20251101214604814.png)

工作流dsl

```yml
app:
  description: ''
  icon: 🤖
  icon_background: '#FFEAD5'
  mode: advanced-chat
  name: 85-dify案例分享-不用等 OpenAI 邀请，Dify+Sora2工作流实测：写实动漫视频随手做，插件+教程全送2
  use_icon_as_answer_icon: false
dependencies:
- current_identifier: null
  type: package
  value:
    plugin_unique_identifier: wwwzhouhui/sora2_text2video:0.0.3@3c5bac1546d3a6f8d2138d4d41ef3e59ad9475f45023a382149dd713a7628784
    version: null
kind: app
version: 0.4.0
workflow:
  conversation_variables: []
  environment_variables: []
  features:
    file_upload:
      allowed_file_extensions:
      - .JPG
      - .JPEG
      - .PNG
      - .GIF
      - .WEBP
      - .SVG
      allowed_file_types:
      - image
      allowed_file_upload_methods:
      - local_file
      - remote_url
      enabled: false
      fileUploadConfig:
        audio_file_size_limit: 500
        batch_count_limit: 50
        file_size_limit: 100
        image_file_size_limit: 100
        video_file_size_limit: 500
        workflow_file_upload_limit: 10
      image:
        enabled: false
        number_limits: 3
        transfer_methods:
        - local_file
        - remote_url
      number_limits: 3
    opening_statement: ''
    retriever_resource:
      enabled: true
    sensitive_word_avoidance:
      enabled: false
    speech_to_text:
      enabled: false
    suggested_questions: []
    suggested_questions_after_answer:
      enabled: false
    text_to_speech:
      enabled: false
      language: ''
      voice: ''
  graph:
    edges:
    - data:
        isInIteration: false
        isInLoop: false
        sourceType: start
        targetType: tool
      id: 1755656337314-source-1759375946052-target
      source: '1755656337314'
      sourceHandle: source
      target: '1759375946052'
      targetHandle: target
      type: custom
      zIndex: 0
    - data:
        isInLoop: false
        sourceType: tool
        targetType: answer
      id: 1759375946052-source-1758014210056-target
      source: '1759375946052'
      sourceHandle: source
      target: '1758014210056'
      targetHandle: target
      type: custom
      zIndex: 0
    nodes:
    - data:
        desc: ''
        selected: false
        title: 开始
        type: start
        variables:
        - default: ''
          hint: ''
          label: 图片
          max_length: 256
          options: []
          placeholder: ''
          required: false
          type: text-input
          variable: picturs
        - default: ''
          hint: ''
          label: 提示词
          max_length: 256
          options: []
          placeholder: ''
          required: true
          type: text-input
          variable: prompt
      height: 115
      id: '1755656337314'
      position:
        x: -387
        y: 276
      positionAbsolute:
        x: -387
        y: 276
      selected: true
      sourcePosition: right
      targetPosition: left
      type: custom
      width: 242
    - data:
        answer: '{{#1759375946052.text#}}'
        desc: ''
        selected: false
        title: 直接回复
        type: answer
        variables: []
      height: 104
      id: '1758014210056'
      position:
        x: 358
        y: 276
      positionAbsolute:
        x: 358
        y: 276
      selected: false
      sourcePosition: right
      targetPosition: left
      type: custom
      width: 242
    - data:
        desc: ''
        is_team_authorization: true
        output_schema: null
        paramSchemas:
        - auto_generate: null
          default: null
          form: llm
          human_description:
            en_US: The text prompt to generate video from. Describe the scene, actions,
              and visual details you want to see in the video. For example "A golden
              retriever playing in a sunny park with children running around".
            ja_JP: The text prompt to generate video from. Describe the scene, actions,
              and visual details you want to see in the video. For example "A golden
              retriever playing in a sunny park with children running around".
            pt_BR: The text prompt to generate video from. Describe the scene, actions,
              and visual details you want to see in the video. For example "A golden
              retriever playing in a sunny park with children running around".
            zh_Hans: 用于生成视频的文本提示。详细描述您希望在视频中看到的场景、动作和视觉细节。例如"一只金毛犬在阳光明媚的公园里玩耍,周围有孩子们在奔跑"。
          label:
            en_US: Prompt
            ja_JP: Prompt
            pt_BR: Prompt
            zh_Hans: 提示词
          llm_description: Text prompt that describes the desired video content in
            detail. The more specific and descriptive about scenes, actions, camera
            movements, lighting, and atmosphere, the better the generated video quality.
          max: null
          min: null
          name: prompt
          options: []
          placeholder: null
          precision: null
          required: true
          scope: null
          template: null
          type: string
        - auto_generate: null
          default: landscape
          form: form
          human_description:
            en_US: Video orientation format. Landscape (16:9) is suitable for computer
              viewing, portrait for mobile devices.
            ja_JP: Video orientation format. Landscape (16:9) is suitable for computer
              viewing, portrait for mobile devices.
            pt_BR: Video orientation format. Landscape (16:9) is suitable for computer
              viewing, portrait for mobile devices.
            zh_Hans: 视频方向格式。横屏(16:9)适合电脑观看,竖屏适合移动设备。
          label:
            en_US: Orientation
            ja_JP: Orientation
            pt_BR: Orientation
            zh_Hans: 视频方向
          llm_description: ''
          max: null
          min: null
          name: orientation
          options:
          - icon: ''
            label:
              en_US: Landscape (16:9)
              ja_JP: Landscape (16:9)
              pt_BR: Landscape (16:9)
              zh_Hans: 横屏 (16:9)
            value: landscape
          - icon: ''
            label:
              en_US: Portrait (9:16)
              ja_JP: Portrait (9:16)
              pt_BR: Portrait (9:16)
              zh_Hans: 竖屏 (9:16)
            value: portrait
          placeholder: null
          precision: null
          required: false
          scope: null
          template: null
          type: select
        params:
          orientation: ''
          prompt: ''
        provider_id: wwwzhouhui/sora2_text2video/sora2
        provider_name: wwwzhouhui/sora2_text2video/sora2
        provider_type: builtin
        selected: false
        title: 文生视频
        tool_configurations:
          duration:
            type: constant
            value: '15'
          input_reference:
            type: constant
            value: null
          model:
            type: constant
            value: sora-2
          orientation:
            type: constant
            value: landscape
          private:
            type: constant
            value: 'true'
          size:
            type: constant
            value: large
          watermark:
            type: constant
            value: 'false'
        tool_description: 使用 3模型从文本提示生成高质量视频。支持各种视频风格和详细场景描述。
        tool_label: 文生视频
        tool_name: text2video
        tool_node_version: '2'
        tool_parameters:
          image_urls:
            type: mixed
            value: '{{#1755656337314.picturs#}}'
          prompt:
            type: mixed
            value: '{{#1755656337314.prompt#}}'
        type: tool
      height: 245
      id: '1759375946052'
      position:
        x: -31
        y: 276
      positionAbsolute:
        x: -31
        y: 276
      selected: false
      sourcePosition: right
      targetPosition: left
      type: custom
      width: 242
    viewport:
      x: 499
      y: 111.5
      zoom: 1
  rag_pipeline_variables: []
```



### 模式一：文生视频（Text-to-Video）

1. 在 Dify 工作流中添加"文生视频"工具
2. 在插件设置中配置聚芯映画 API Key
3. 输入视频描述提示词
4. 选择视频方向:
   - `portrait`: 竖屏 (适合手机短视频)
   - `landscape`: 横屏 (适合宽屏播放)
5. 选择视频尺寸: `large` (高质量)
6. 选择模型:
   - `sora-2`: 标准质量模型
   - `sora-2-pro`: 高质量模型
7. 设置视频时长: 固定 15 秒
8. 选择是否添加水印
9. 选择是否设为私密
10. **留空图片URL参数**
11. 运行工具生成视频

**示例:**
```
提示词: "一只金毛犬在阳光明媚的公园里玩耍，周围有孩子们在奔跑"
视频方向: portrait
尺寸: large
模型: sora-2
时长: 15秒
水印: 否
私密: 是
图片URL: (留空)
→ 生成文生视频
```

### 模式二：图生视频（Image-to-Video）

1. 在 Dify 工作流中添加"文生视频"工具
2. 在插件设置中配置聚芯映画 API Key
3. 输入动画描述提示词
4. **输入图片URL** (支持以下格式):
   - 单个URL: `https://example.com/image.jpg`
   - 多个URL（逗号分隔）: `https://example.com/img1.jpg, https://example.com/img2.jpg`
   - 多个URL（换行分隔）:
     ```
     https://example.com/img1.jpg
     https://example.com/img2.jpg
     ```
5. 配置其他参数（方向、模型等）
6. 运行工具生成动画视频

**示例:**
```
提示词: "make animate"
视频方向: portrait
图片URL: https://filesystem.site/cdn/20250612/VfgB5ubjInVt8sG6rzMppxnu7gEfde.png
→ 生成图生视频
```

### 提示词建议

为获得最佳视频生成效果，我们建议:

**文生视频提示词:**
- **详细描述**: 提供场景、动作、镜头运动、光线等具体信息
- **清晰表达**: 使用简洁明确的语言进行描述
- **镜头指导**: 可以指定镜头运动方式，如"缓慢推进"、"环绕拍摄"

示例:
```
一只金毛犬在阳光明媚的公园里玩耍,周围有孩子们在奔跑,
镜头缓慢推进并环绕拍摄,自然光线明亮
```

**图生视频提示词:**
- **动作描述**: 描述希望图片中的元素如何动起来
- **简洁明了**: 通常使用简短的动作指令即可
- **保持一致**: 提示词应该与图片内容相关

示例:
```
make animate
让画面动起来
添加自然的动态效果
```

## ⚙️ 技术实现

### 核心工作流程

#### 视频生成流程:
1. **参数解析**: 解析输入参数，判断生成模式（文生或图生）
2. **任务创建**: 向聚芯映画 API 提交视频生成请求
3. **状态轮询**: 通过定期API调用监控任务状态
4. **进度追踪**: 显示生成进度 (排队 → 处理 → 完成)
5. **结果提取**: 自动提取视频URL、缩略图、GIF预览
6. **结果返回**: 返回完整的视频信息

### API调用模式

```python
# 1. 创建视频任务 (使用 JSON 格式)
POST https://api.jxincm.cn/v1/video/create
Headers:
  - Authorization: Bearer {api_key}
  - Content-Type: application/json
Body:
  {
    "prompt": "视频描述",
    "model": "sora-2",
    "orientation": "portrait",
    "size": "large",
    "duration": 15,
    "watermark": false,
    "private": true,
    "images": []  # 文生视频为空，图生视频包含图片URL
  }

# 2. 轮询状态
GET https://api.jxincm.cn/v1/video/query?id={video_id}
Response: {
  "id": "sora-2:task_xxx",
  "status": "completed",
  "progress": 100,
  "detail": {
    "url": "https://.../video.mp4",
    "thumbnail": "https://.../thumbnail.jpg",
    "gif": "https://.../preview.gif"
  }
}
```

### 关键实现细节

**任务创建:**
```python
# 构建请求体
payload = {
    "prompt": prompt,
    "model": model,
    "orientation": orientation,
    "size": size,
    "duration": 15,
    "watermark": watermark,
    "private": private,
    "images": image_urls if image_urls else []  # 自动切换模式
}
```

**进度轮询:**
```python
while attempt < max_attempts:
    response = conn.request("GET", f"/v1/video/query?id={video_id}")
    status = data.get("status")
    progress = data.get("progress")

    if status == "completed":
        # 提取视频URL、缩略图、GIF
        video_url = detail.get("url")
        thumbnail_url = detail.get("thumbnail")
        gif_url = detail.get("gif")
```

## 🔍 故障排查

### 常见问题

1. **API Key 无效**
   - 检查 API Key 格式是否正确
   - 确认 API Key 有效且有足够额度
   - 验证聚芯映画平台账户状态

2. **生成超时**
   - 检查网络连接稳定性
   - 视频生成通常需要 2-10 分钟
   - 尝试简化提示词描述
   - 如服务器繁忙请稍后重试

3. **图片URL无效**
   - 确保图片URL可以公开访问
   - 检查图片格式是否支持（JPG、PNG、WebP等）
   - 验证URL格式正确无误

4. **提示词被拒绝**
   - 避免敏感或不当内容
   - 使用更通用的描述
   - 遵守内容政策指南

### 错误代码

- `401`: API Key 无效或未授权
- `429`: API 调用频率超限
- `500`: 服务器内部错误
- `Timeout`: 请求超时(网络或服务器问题)

## 📊 性能指标

- **请求超时**: 30秒 (API调用), 10分钟 (总轮询时间)
- **平均生成时间**: 2-10分钟 (根据复杂度和队列长度变化)
- **视频时长**: 15秒 (固定)
- **支持格式**: MP4
- **视频方向**:
  - portrait (竖屏)
  - landscape (横屏)
- **视频尺寸**: large (高质量)
- **模型选择**:
  - sora-2 (标准质量)
  - sora-2-pro (高质量)
- **生成模式**:
  - 文生视频 (无图片URL)
  - 图生视频 (提供图片URL)
- **输出内容**:
  - 视频地址 (主要播放链接)
  - 缩略图 (预览图)
  - GIF预览 (动态预览)
- **轮询间隔**: 5秒 (实时进度更新)

## 🔒 隐私与安全

请参阅 [PRIVACY.md](./PRIVACY.md) 了解数据处理和隐私政策的详细信息。

要点:
- 不在本地存储提示词或视频
- 仅在生成过程中临时处理
- API Key 安全存储在 Dify 环境中
- 数据由聚芯映画按其隐私政策处理
- 图片URL由用户提供，插件不存储或缓存

## 📋 开发规范

本插件遵循 Dify 插件开发最佳实践:

- ✅ Generator 响应处理
- ✅ 实时进度追踪
- ✅ 自动 URL 提取
- ✅ 完整的错误处理机制
- ✅ 双语支持 (中文/英文)
- ✅ 标准聚芯映画 API 集成
- ✅ 双模式支持（文生/图生）

## 🤝 贡献

欢迎提交 Issues 和 Pull Requests 来改进本插件!

## 📄 许可证

本项目采用 MIT 许可证。

## 🔗 相关链接

- [聚芯映画官方网站](https://jxincm.cn)
- [Dify 官方文档](https://docs.dify.ai)
- [插件 GitHub 仓库](https://github.com/wwwzhouhui/sora2)

## 📦 版本说明

### 0.0.2 (2025-11-01) 🆕
- **API切换**: 从 302.AI 迁移到聚芯映画 (JXINCM) API
- **双模式支持**: 支持文生视频和图生视频两种模式
- **多图片支持**: 图生视频模式支持多个图片URL输入
- **参数优化**: 简化参数配置，固定15秒时长
- **输出增强**: 返回视频地址、缩略图和GIF预览
- **进度显示**: 完整的任务创建和进度追踪信息
- **智能模式**: 根据图片URL参数自动切换生成模式

### 0.0.1 (2025-10-02)
- 首次发布，支持文生视频功能
