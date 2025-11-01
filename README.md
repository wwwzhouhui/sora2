[中文](./README_CN.md) ｜ English

[Project Source Code](https://github.com/wwwzhouhui/sora2)

# Sora2 Text-to-Video / Image-to-Video Dify Plugin

## 📖 Project Overview

This is a comprehensive Dify plugin based on JXINCM Sora-2 API that supports both text-to-video and image-to-video generation modes. Generate high-quality videos from text descriptions or create animated videos from image URLs, with real-time progress tracking. The plugin offers rich features including landscape/portrait orientation, watermark control, and multiple model selection.

## ✨ Key Features

- 🎬 **Dual Mode Video Generation**: Support both text-to-video and image-to-video modes
- 📸 **Multi-Image Support**: Image-to-video mode supports multiple image URLs
- 🔄 **Smart Mode Switching**: Automatically switch generation mode based on image URL input
- 📐 **Multiple Orientations**: Support landscape and portrait video formats
- 🎯 **High-Quality Output**: Powered by JXINCM Sora-2 and Sora-2-Pro models
- 🔗 **Complete Result Return**: Returns video URL, thumbnail, and GIF preview
- 🔄 **Real-time Progress Tracking**: Display full process status from queued to completed
- 🛡️ **Comprehensive Error Handling**: User-friendly error messages and solutions
- 🌐 **Bilingual Support**: Supports both English and Chinese interface

## 🏗️ Project Architecture

```
sora2/
├── manifest.yaml              # Plugin manifest file
├── main.py                   # Plugin entry point
├── requirements.txt          # Python dependencies
├── README.md                # English documentation
├── README_CN.md             # Chinese documentation
├── PRIVACY.md               # Privacy policy
├── icon.svg                 # Plugin icon
├── provider/                # Service provider configuration
│   ├── sora2.yaml          # sora2 provider config
│   └── sora2_provider.py   # Provider implementation
└── tools/                   # Tool implementation
    ├── text2video.yaml     # Video generation tool config
    └── text2video.py       # Video generation tool implementation
```

## 🚀 Quick Start

### 1. Get JXINCM API Key

1. Visit [JXINCM Official Website](https://api.jxincm.cn/)
2. Register and login to your account
3. Get your API Key

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Plugin in Dify

1. Upload the plugin folder to Dify plugin directory
2. Enable the plugin in Dify management interface
3. Configure JXINCM API Key

## 🔧 Usage

### Basic Usage

1. Add the "Sora2 Video Tools" tool in Dify workflow

2. Configure API Key

   ![img](https://mypicture-1258720957.cos.ap-nanjing.myqcloud.com/Obsidian/QQ_1762004619048.png.png)

![img](https://mypicture-1258720957.cos.ap-nanjing.myqcloud.com/Obsidian/QQ_1762004668206.png.png)

  Workflow Example

![image-20251101214604814](https://mypicture-1258720957.cos.ap-nanjing.myqcloud.com/Obsidian/image-20251101214604814.png.png)

Workflow DSL Configuration

```yaml
app:
  description: ''
  icon: 🤖
  icon_background: '#FFEAD5'
  mode: advanced-chat
  name: 85-Dify Case Study - No Need to Wait for OpenAI Invitation, Dify+Sora2 Workflow Test: Create Realistic Animated Videos Easily, Plugin + Tutorial Included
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
        title: Start
        type: start
        variables:
        - default: ''
          hint: ''
          label: Images
          max_length: 256
          options: []
          placeholder: ''
          required: false
          type: text-input
          variable: picturs
        - default: ''
          hint: ''
          label: Prompt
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
        title: Direct Reply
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
        title: Text to Video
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
        tool_description: Generate high-quality videos from text prompts using Sora-2 model. Support various video styles and detailed scene descriptions.
        tool_label: Text to Video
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



### Mode 1: Text-to-Video

1. Add "Text to Video" tool in Dify workflow
2. Configure JXINCM API Key in plugin settings
3. Input video description prompt
4. Select video orientation:
   - `portrait`: Vertical (suitable for mobile short videos)
   - `landscape`: Horizontal (suitable for widescreen playback)
5. Select video size: `large` (high quality)
6. Select model:
   - `sora-2`: Standard quality model
   - `sora-2-pro`: High quality model
7. Set video duration: Fixed at 15 seconds
8. Choose whether to add watermark
9. Choose whether to make it private
10. **Leave image URL parameter empty**
11. Run the tool to generate video

**Example:**
```
Prompt: "A golden retriever playing in a sunny park with children running around"
Orientation: portrait
Size: large
Model: sora-2
Duration: 15 seconds
Watermark: No
Private: Yes
Image URLs: (leave empty)
→ Generate text-to-video
```

### Mode 2: Image-to-Video

1. Add "Text to Video" tool in Dify workflow
2. Configure JXINCM API Key in plugin settings
3. Input animation description prompt
4. **Input image URLs** (supports the following formats):
   - Single URL: `https://example.com/image.jpg`
   - Multiple URLs (comma-separated): `https://example.com/img1.jpg, https://example.com/img2.jpg`
   - Multiple URLs (newline-separated):
     ```
     https://example.com/img1.jpg
     https://example.com/img2.jpg
     ```
5. Configure other parameters (orientation, model, etc.)
6. Run the tool to generate animated video

**Example:**
```
Prompt: "make animate"
Orientation: portrait
Image URLs: https://filesystem.site/cdn/20250612/VfgB5ubjInVt8sG6rzMppxnu7gEfde.png
→ Generate image-to-video
```

### Prompt Suggestions

For best video generation results, we recommend:

**Text-to-Video Prompts:**
- **Detailed Description**: Provide specific information about scenes, actions, camera movements, lighting
- **Clear Expression**: Use concise and clear language
- **Camera Direction**: Specify camera movements like "slow push-in", "orbit shot"

Example:
```
A golden retriever playing in a sunny park with children running around,
camera slowly pushing in and orbiting, bright natural lighting
```

**Image-to-Video Prompts:**
- **Action Description**: Describe how elements in the image should animate
- **Keep It Simple**: Usually short action commands work best
- **Stay Consistent**: Prompt should relate to the image content

Example:
```
make animate
bring the scene to life
add natural dynamic effects
```

## ⚙️ Technical Implementation

### Core Workflow

#### Video Generation Flow:
1. **Parameter Parsing**: Parse input parameters, determine generation mode (text or image)
2. **Task Creation**: Submit video generation request to JXINCM API
3. **Status Polling**: Monitor task status via periodic API calls
4. **Progress Tracking**: Display generation progress (queued → processing → completed)
5. **Result Extraction**: Auto-extract video URL, thumbnail, GIF preview
6. **Result Return**: Return complete video information

### API Call Pattern

```python
# 1. Create video task (using JSON format)
POST https://api.jxincm.cn/v1/video/create
Headers:
  - Authorization: Bearer {api_key}
  - Content-Type: application/json
Body:
  {
    "prompt": "description",
    "model": "sora-2",
    "orientation": "portrait",
    "size": "large",
    "duration": 15,
    "watermark": false,
    "private": true,
    "images": []  # Empty for text-to-video, contains URLs for image-to-video
  }

# 2. Poll for status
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

### Key Implementation Details

**Task Creation:**
```python
# Build request body
payload = {
    "prompt": prompt,
    "model": model,
    "orientation": orientation,
    "size": size,
    "duration": 15,
    "watermark": watermark,
    "private": private,
    "images": image_urls if image_urls else []  # Auto-switch mode
}
```

**Progress Polling:**
```python
while attempt < max_attempts:
    response = conn.request("GET", f"/v1/video/query?id={video_id}")
    status = data.get("status")
    progress = data.get("progress")

    if status == "completed":
        # Extract video URL, thumbnail, GIF
        video_url = detail.get("url")
        thumbnail_url = detail.get("thumbnail")
        gif_url = detail.get("gif")
```

## 🔍 Troubleshooting

### Common Issues

1. **Invalid API Key**
   - Check if API Key format is correct
   - Confirm API Key is valid and has sufficient quota
   - Verify JXINCM platform account status

2. **Generation Timeout**
   - Check network connection stability
   - Video generation typically takes 2-10 minutes
   - Try simplifying prompt description
   - Retry later if server is busy

3. **Invalid Image URL**
   - Ensure image URL is publicly accessible
   - Check if image format is supported (JPG, PNG, WebP, etc.)
   - Verify URL format is correct

4. **Prompt Rejected**
   - Avoid sensitive or inappropriate content
   - Use more general descriptions
   - Follow content policy guidelines

### Error Codes

- `401`: Invalid or unauthorized API Key
- `429`: API call rate limit exceeded
- `500`: Internal server error
- `Timeout`: Request timeout (network or server issue)

## 📊 Performance Metrics

- **Request Timeout**: 30 seconds (API calls), 10 minutes (total polling)
- **Average Generation Time**: 2-10 minutes (varies by complexity and queue length)
- **Video Duration**: 15 seconds (fixed)
- **Supported Format**: MP4
- **Video Orientation**:
  - portrait (vertical)
  - landscape (horizontal)
- **Video Size**: large (high quality)
- **Model Selection**:
  - sora-2 (standard quality)
  - sora-2-pro (high quality)
- **Generation Modes**:
  - Text-to-video (no image URLs)
  - Image-to-video (with image URLs)
- **Output Content**:
  - Video URL (main playback link)
  - Thumbnail (preview image)
  - GIF preview (animated preview)
- **Polling Interval**: 5 seconds (real-time progress updates)

## 🔒 Privacy & Security

Please refer to [PRIVACY.md](./PRIVACY.md) for detailed information about data handling and privacy policy.

Key points:
- No local storage of prompts or videos
- Temporary processing only during generation
- API Key stored securely in Dify environment
- Data processed by JXINCM according to their privacy policy
- Image URLs provided by users, plugin does not store or cache them

## 📋 Development Standards

This plugin follows Dify plugin development best practices:

- ✅ Generator response processing
- ✅ Real-time progress tracking
- ✅ Automatic URL extraction
- ✅ Complete error handling mechanism
- ✅ Bilingual support (English/Chinese)
- ✅ Standard JXINCM API integration
- ✅ Dual mode support (text/image)

## 🤝 Contributing

Welcome to submit Issues and Pull Requests to improve this plugin!

## 📄 License

This project is licensed under the MIT License.

## 🔗 Related Links

- [JXINCM Official Website](https://jxincm.cn)
- [Dify Official Documentation](https://docs.dify.ai)
- [Plugin GitHub Repository](https://github.com/wwwzhouhui/sora2)

## 📦 Release Notes

### 0.0.2 (2025-11-01) 🆕
- **API Migration**: Migrated from 302.AI to JXINCM API
- **Dual Mode Support**: Support both text-to-video and image-to-video modes
- **Multi-Image Support**: Image-to-video mode supports multiple image URLs
- **Parameter Optimization**: Simplified parameter configuration, fixed 15-second duration
- **Enhanced Output**: Returns video URL, thumbnail, and GIF preview
- **Progress Display**: Complete task creation and progress tracking information
- **Smart Mode**: Auto-switch generation mode based on image URL parameter

### 0.0.1 (2025-10-02)
- Initial release with text-to-video generation
