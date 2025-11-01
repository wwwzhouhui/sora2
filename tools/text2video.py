import json
import time
from collections.abc import Generator
import http.client
from urllib.parse import urlencode, quote
from dify_plugin.entities.tool import ToolInvokeMessage
from dify_plugin import Tool

class Text2VideoTool(Tool):
    def _invoke(
        self, tool_parameters: dict
    ) -> Generator[ToolInvokeMessage, None, None]:
        """
        基于聚芯映画 Sora-2 API 的文生视频工具

        Args:
            tool_parameters: 工具参数字典,包含 prompt, orientation, size, model, duration, watermark, private

        Yields:
            ToolInvokeMessage: 工具调用消息,包括进度反馈和最终视频结果
        """
        # 1. 获取 API 配置
        api_key = self.runtime.credentials.get("api_key")

        # 2. 获取和验证参数
        prompt = tool_parameters.get("prompt", "")
        if not prompt:
            yield self.create_text_message("❌ 请输入视频描述提示词")
            return

        orientation = tool_parameters.get("orientation", "portrait")
        size = tool_parameters.get("size", "large")
        model = tool_parameters.get("model", "sora-2")

        # 确保 duration 是整数类型
        duration = tool_parameters.get("duration", 15)
        if isinstance(duration, str):
            duration = int(duration)

        # 确保 watermark 和 private 是布尔类型
        watermark = tool_parameters.get("watermark", False)
        if isinstance(watermark, str):
            watermark = watermark.lower() in ['true', '1', 'yes']

        private = tool_parameters.get("private", True)
        if isinstance(private, str):
            private = private.lower() in ['true', '1', 'yes']

        # 获取和解析图片URL
        image_urls_str = tool_parameters.get("image_urls", "")
        image_urls = self._parse_image_urls(image_urls_str) if image_urls_str else []

        try:
            # 显示提交任务的详细信息
            yield self.create_text_message("🚀 正在提交视频生成任务...")
            yield self.create_text_message(f"📝 提示词: {prompt[:100]}{'...' if len(prompt) > 100 else ''}")
            yield self.create_text_message(f"🎬 视频方向: {orientation}")
            yield self.create_text_message(f"📏 视频尺寸: {size}")
            yield self.create_text_message(f"⏱️ 视频时长: {duration}秒")
            yield self.create_text_message(f"🤖 模型: {model}")
            yield self.create_text_message(f"💧 水印: {watermark}")
            yield self.create_text_message(f"🔒 私密: {private}")
            if image_urls:
                yield self.create_text_message(f"🖼️ 图片数量: {len(image_urls)}张")
                yield self.create_text_message("📸 图生视频模式")
            else:
                yield self.create_text_message("✍️ 文生视频模式")

            # 3. 步骤1: 创建视频任务
            video_id, error_msg = self._create_video_task(
                api_key, prompt, orientation, size, model, duration, watermark, private, image_urls
            )

            if not video_id:
                yield self.create_text_message("❌ 创建视频任务失败")
                if error_msg:
                    yield self.create_text_message(f"📋 错误详情: {error_msg}")
                return

            yield self.create_text_message("✅ 任务已创建")
            yield self.create_text_message(f"📋 任务ID: {video_id}")

            # 4. 步骤2: 轮询任务状态
            yield self.create_text_message("⏳ 开始轮询任务状态...")

            # 使用Generator方式处理轮询，实时显示进度
            for message in self._poll_video_status_generator(api_key, video_id):
                yield message

            # 获取最终结果
            video_result = self._get_video_result(api_key, video_id)

            # 5. 返回最终结果
            if video_result and video_result.get("status") == "completed":
                video_url = video_result.get("video_url")
                thumbnail_url = video_result.get("thumbnail_url")
                gif_url = video_result.get("gif_url")

                if video_url:
                    yield self.create_text_message("🎉 视频生成成功!")
                    yield self.create_text_message(f"📋 视频ID: {video_id}")
                    yield self.create_text_message(f"🔗 视频地址: {video_url}")
                   # yield self.create_link_message(video_url)

                    if thumbnail_url:
                        yield self.create_text_message(f"🖼️ 缩略图: {thumbnail_url}")

                    if gif_url:
                        yield self.create_text_message(f"🎬 GIF预览: {gif_url}")
                else:
                    yield self.create_text_message("⚠️ 视频已完成但未获取到播放地址")
                    yield self.create_text_message(f"📋 视频ID: {video_id}")
            elif video_result and video_result.get("status") == "failed":
                error = video_result.get("error", "未知错误")
                yield self.create_text_message(f"❌ 视频生成失败: {error}")
                yield self.create_text_message(f"📋 任务ID: {video_id}")
            else:
                yield self.create_text_message("⚠️ 视频生成超时或状态异常，请稍后使用任务ID查询")
                yield self.create_text_message(f"📋 任务ID: {video_id}")

        except Exception as e:
            yield self.create_text_message(f"❌ 生成视频时出现错误: {str(e)}")
            yield self.create_text_message("💡 可能的解决方案:")
            yield self.create_text_message("1. 检查 API Key 是否有效")
            yield self.create_text_message("2. 确认提示词描述清晰且符合规范")
            yield self.create_text_message("3. 稍后重试，可能是服务器繁忙")

    def _create_video_task(
        self, api_key: str, prompt: str, orientation: str, size: str,
        model: str, duration: int, watermark: bool, private: bool, image_urls: list = None
    ) -> tuple:
        """
        创建视频生成任务 (使用 JSON 格式提交)

        Args:
            api_key: 聚芯映画 API密钥
            prompt: 视频描述提示词
            orientation: 视频方向 ("portrait" 或 "landscape")
            size: 视频尺寸 ("large")
            model: 模型名称 (sora-2 或 sora-2-pro)
            duration: 视频时长 (15秒)
            watermark: 是否添加水印
            private: 是否私密
            image_urls: 可选的图片URL列表

        Returns:
            (video_id, error_message) 元组,成功时error_message为None
        """
        try:
            conn = http.client.HTTPSConnection("api.jxincm.cn", timeout=30)

            # 构建 JSON 请求体
            payload = {
                "prompt": prompt,
                "model": model,
                "orientation": orientation,
                "size": size,
                "duration": int(duration),  # 明确转换为整数
                "watermark": bool(watermark),  # 明确转换为布尔值
                "private": bool(private),  # 明确转换为布尔值
                "images": image_urls if image_urls else []  # 使用传入的图片URL列表
            }

            # 转换为 JSON 字符串
            payload_json = json.dumps(payload)

            # 调试：打印请求体（生产环境应移除）
            # print(f"DEBUG: Sending payload: {payload_json}")

            headers = {
                'Authorization': f'Bearer {api_key}',
                'Content-Type': 'application/json'
            }

            conn.request("POST", "/v1/video/create", payload_json, headers)
            response = conn.getresponse()

            response_body = response.read().decode("utf-8")
            conn.close()

            # 调试：打印响应（生产环境应移除）
            # print(f"DEBUG: Response status: {response.status}")
            # print(f"DEBUG: Response body: {response_body}")

            if response.status == 200 or response.status == 201:
                data = json.loads(response_body)
                video_id = data.get("id")
                if video_id:
                    # 调试：打印获取到的 video_id
                    # print(f"DEBUG: Got video_id: {video_id}")
                    return (video_id, None)
                else:
                    return (None, f"API响应中未找到id字段。响应内容: {response_body[:200]}")
            else:
                # 尝试解析错误信息
                try:
                    error_data = json.loads(response_body)
                    error_msg = error_data.get("error", response_body[:500])
                except:
                    error_msg = response_body[:500]
                return (None, f"API返回错误 (状态码 {response.status}): {error_msg}")

        except Exception as e:
            return (None, f"创建视频任务失败: {str(e)}")

    def _poll_video_status_generator(
        self,
        api_key: str,
        video_id: str,
        max_attempts: int = 120,
        poll_interval: int = 5
    ) -> Generator[ToolInvokeMessage, None, None]:
        """
        轮询视频生成状态 (Generator版本,用于实时显示进度)

        Args:
            api_key: 聚芯映画 API密钥
            video_id: 视频任务ID
            max_attempts: 最大轮询次数 (默认120次 = 10分钟)
            poll_interval: 轮询间隔秒数 (默认5秒)

        Yields:
            ToolInvokeMessage: 进度更新消息
        """
        attempt = 0
        last_status = None
        last_progress = -1
        shown_progress_milestones = set()

        while attempt < max_attempts:
            try:
                conn = http.client.HTTPSConnection("api.jxincm.cn", timeout=30)

                headers = {
                    'Authorization': f'Bearer {api_key}'
                }

                # 调用查询接口 - 对 video_id 进行 URL 编码以处理可能的特殊字符
                encoded_video_id = quote(video_id, safe='')
                conn.request("GET", f"/v1/video/query?id={encoded_video_id}", headers=headers)
                response = conn.getresponse()

                if response.status == 200:
                    data = json.loads(response.read().decode("utf-8"))
                    conn.close()

                    status = data.get("status", "unknown")
                    progress = data.get("progress", 0)

                    # 状态变化时显示消息
                    if status != last_status:
                        last_status = status
                        status_messages = {
                            "pending": "⏱️ 任务排队中...",
                            "queued": "⏱️ 任务已进入队列...",
                            "processing": "🎨 正在生成视频...",
                            "completed": "✅ 视频生成完成!",
                            "failed": "❌ 视频生成失败",
                            "error": "❌ 发生错误"
                        }
                        msg = status_messages.get(status, f"📊 状态: {status}")
                        yield self.create_text_message(msg)

                    # 进度更新 (每10%显示一次)
                    if progress > last_progress:
                        progress_milestone = (progress // 10) * 10
                        if progress_milestone > 0 and progress_milestone not in shown_progress_milestones:
                            shown_progress_milestones.add(progress_milestone)
                            yield self.create_text_message(f"⏳ 生成进度: {progress_milestone}%")
                        last_progress = progress

                    # 检查是否完成或失败
                    if status in ["completed", "failed", "error", "cancelled"]:
                        return  # 结束轮询

                    # 继续等待
                    time.sleep(poll_interval)
                    attempt += 1

                else:
                    error_body = response.read().decode("utf-8")
                    conn.close()
                    if attempt >= max_attempts - 1:
                        yield self.create_text_message(f"⚠️ 查询状态失败 (状态码: {response.status})")
                    time.sleep(poll_interval)
                    attempt += 1

            except Exception as e:
                # 轮询过程中出错,继续尝试
                time.sleep(poll_interval)
                attempt += 1
                if attempt >= max_attempts:
                    yield self.create_text_message(f"⚠️ 轮询视频状态出错: {str(e)}")
                    return

        # 超时
        yield self.create_text_message("⏰ 轮询超时,视频生成时间较长")

    def _get_video_result(self, api_key: str, video_id: str) -> dict:
        """
        获取视频最终结果

        Args:
            api_key: 聚芯映画 API密钥
            video_id: 视频任务ID

        Returns:
            视频结果字典,包含status、video_url等信息
        """
        try:
            conn = http.client.HTTPSConnection("api.jxincm.cn", timeout=30)

            headers = {
                'Authorization': f'Bearer {api_key}'
            }

            # 对 video_id 进行 URL 编码
            encoded_video_id = quote(video_id, safe='')
            conn.request("GET", f"/v1/video/query?id={encoded_video_id}", headers=headers)
            response = conn.getresponse()

            if response.status == 200:
                data = json.loads(response.read().decode("utf-8"))
                conn.close()

                status = data.get("status", "unknown")

                if status == "completed":
                    # 从响应中提取视频相关 URL
                    # 优先使用 detail 中的信息
                    detail = data.get("detail", {})
                    video_url = detail.get("url")

                    # 如果 detail.url 不存在，再尝试顶层的 video_url
                    if not video_url:
                        video_url = data.get("video_url")

                    # 提取缩略图和GIF预览URL
                    thumbnail_url = detail.get("thumbnail")
                    gif_url = detail.get("gif")

                    # 调试信息（临时启用以查看响应结构）
                    import sys
                    print(f"DEBUG: Extracted video_url: {video_url}", file=sys.stderr)
                    print(f"DEBUG: detail.url: {detail.get('url')}", file=sys.stderr)
                    print(f"DEBUG: detail.thumbnail: {thumbnail_url}", file=sys.stderr)
                    print(f"DEBUG: detail.gif: {gif_url}", file=sys.stderr)
                    print(f"DEBUG: top-level video_url: {data.get('video_url')}", file=sys.stderr)
                    print(f"DEBUG: Response keys: {list(data.keys())}", file=sys.stderr)
                    if detail:
                        print(f"DEBUG: detail keys: {list(detail.keys())}", file=sys.stderr)

                    return {
                        "status": "completed",
                        "video_url": video_url,
                        "thumbnail_url": thumbnail_url,
                        "gif_url": gif_url,
                        "data": data
                    }
                elif status in ["failed", "error", "cancelled"]:
                    error = data.get("error", "视频生成失败")
                    return {
                        "status": "failed",
                        "error": error,
                        "data": data
                    }
                else:
                    return {
                        "status": status,
                        "data": data
                    }
            else:
                conn.close()
                return {
                    "status": "error",
                    "error": f"API请求失败 (状态码: {response.status})"
                }

        except Exception as e:
            return {
                "status": "error",
                "error": f"获取视频结果失败: {str(e)}"
            }

    def _parse_image_urls(self, image_urls_str: str) -> list:
        """
        解析图片URL字符串，支持多种分隔符

        Args:
            image_urls_str: 图片URL字符串（支持逗号、换行、空格分隔）

        Returns:
            图片URL列表
        """
        if not image_urls_str:
            return []

        # 首先按换行符分割
        urls = []
        lines = image_urls_str.strip().split('\n')

        for line in lines:
            # 每行再按逗号分割
            parts = line.split(',')
            for part in parts:
                # 清理空格并过滤空字符串
                url = part.strip()
                if url:
                    urls.append(url)

        return urls
