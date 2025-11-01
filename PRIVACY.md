# Privacy Policy

This plugin processes your text prompts and optional image URLs to generate videos using the JXINCM Sora-2 AI model. Here's how your data is handled:

## Data Processing

- **Text Prompts**: Your video description text is sent to JXINCM's Sora-2 API to generate corresponding videos
- **Image URLs**: When provided, image URLs are sent to JXINCM's API for image-to-video generation
- **API Communication**: The plugin communicates with JXINCM servers (https://api.jxincm.cn) to process video generation requests
- **Generated Videos**: Video URLs, thumbnails, and GIF previews are extracted from API responses and returned to your Dify workflow
- **Processing Mode**: Uses JSON POST requests with polling mechanism to ensure reliable video generation

## Data Storage

- **No Local Storage**: The plugin does not permanently store your text prompts, image URLs, or generated video URLs locally
- **Temporary Processing**: All data processing is temporary and happens only during the video generation process
- **API Key Security**: Your JXINCM API key is stored securely within your Dify environment and is not logged or transmitted elsewhere
- **No Image Caching**: Image URLs provided by users are not cached or stored by the plugin

## Third-Party Services

- **JXINCM API**: Your text prompts and image URLs are sent to JXINCM's Sora-2 video generation service
- **Network Communication**: The plugin requires internet connectivity to communicate with JXINCM's servers via HTTPS
- **Service Provider**: JXINCM processes your requests according to their privacy policy
- **Video Hosting**: Generated videos are hosted on JXINCM's content delivery network

## Data Retention

- The plugin does not retain any user data after task completion
- Generated video URLs, thumbnails, and GIF previews are temporarily extracted and immediately returned to your workflow
- No persistent storage of prompts, image URLs, video URLs, or user information within the plugin
- API response data is discarded after processing

## Network Security

- **HTTPS Communication**: All API requests use secure HTTPS protocol
- **Secure Connections**: Connections to JXINCM servers are established over secure channels
- **No Data Logging**: The plugin does not log request/response data to files
- **Minimal Data Exposure**: Only essential data (prompts, image URLs, and video URLs) are processed

## User Control

- **Data Deletion**: Since no data is stored locally, there is nothing to delete from the plugin
- **API Key Management**: Users can update or revoke API keys at any time through Dify settings
- **Request Control**: Users have full control over when and what prompts/images are sent to the API
- **Image URL Control**: Users provide image URLs, and the plugin only uses them for API requests

## Generation Modes

### Text-to-Video Mode
- Only text prompts are sent to the API
- No image data is transmitted

### Image-to-Video Mode
- Text prompts and image URLs are sent to the API
- The plugin does not download or store images
- Image URLs must be publicly accessible
- Images are processed by JXINCM's servers according to their privacy policy

## Compliance

- This plugin follows Dify's plugin development guidelines
- Data handling complies with JXINCM's terms of service
- No personally identifiable information (PII) is collected or stored by the plugin
- Users are responsible for ensuring their prompts and image URLs comply with applicable laws and regulations
- Users should ensure they have rights to use any images referenced by URLs

## Important Notes

- Image URLs provided by users must point to publicly accessible images
- The plugin creator has no control over images hosted at user-provided URLs
- Users are responsible for the content of images they reference
- JXINCM processes image data according to their privacy policy
