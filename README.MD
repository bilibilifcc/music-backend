
# 音乐流媒体后端 API

这是一个基于 Flask 的音乐流媒体后端服务，能够扫描本地音乐文件并提供 RESTful API 接口获取音乐信息。

## 功能特性

- 自动扫描指定目录中的音乐文件
- 提取音乐文件的元数据（标题、艺术家、专辑、流派、年份等）
- 支持多种音频格式：MP3、FLAC、M4A、WAV、OGG
- 分页获取音乐列表（默认每页10条）
- 音乐搜索功能
- 音乐库统计信息
- UTF-8 编码支持，正确显示中文字符

## 支持的音频格式

- `.mp3` - MP3 音频文件
- [.flac](file://d:\拐杖\music-backend\music_files\Ceui%20(セイ)%20-%20今、歩き出す君へ。%20(献给此刻迈步前行的你。).flac) - FLAC 无损音频文件
- `.m4a` - M4A 音频文件
- `.wav` - WAV 音频文件
- `.ogg` - OGG 音频文件

## 安装依赖

```bash
pip install flask mutagen
```

## 快速开始

### 1. 准备项目

确保您已经拥有以下文件：
```
music-backend/
├── app.py
├── models.py
├── music_processor.py
└── README.md
```

### 2. 安装依赖

```bash
pip install flask mutagen
```

### 3. 准备音乐文件

创建 `music_files` 目录并放入您的音乐文件，例如：

```
music-backend/
├── app.py
├── models.py
├── music_processor.py
├── music_files/
│   ├── song1.mp3
│   ├── song2.flac
│   └── album/
│       ├── track1.mp3
│       └── track2.mp3
```

### 4. 运行应用

```bash
python app.py
```

或者指定音乐文件目录：

```bash
MUSIC_DIRECTORY=/path/to/your/music python app.py
```

应用将在 `http://127.0.0.1:5000` 上运行

## API 接口

### 基础信息

- **基础 URL**: `http://127.0.0.1:5000`
- **响应格式**: JSON (UTF-8 编码)

### 接口列表

#### 1. 获取音乐列表（分页）

- **URL**: `GET /api/musics`
- **参数**:
  - `page` (可选, 默认: 1) - 页码
  - `per_page` (可选, 默认: 10, 最大: 50) - 每页数量
- **示例请求**:
  ```
  GET /api/musics?page=1&per_page=10
  ```
- **响应示例**:
  ```json
  {
    "success": true,
    "data": {
      "musics": [
        {
          "id": 1,
          "title": "歌曲标题",
          "artist": "艺术家",
          "album": "专辑名",
          "duration": 213.45,
          "genre": "流派",
          "year": 2022,
          "track_number": 1,
          "created_at": "2023-10-08T10:30:00"
        }
      ],
      "pagination": {
        "current_page": 1,
        "per_page": 10,
        "total_count": 100,
        "total_pages": 10
      }
    }
  }
  ```

#### 2. 根据 ID 获取单个音乐信息

- **URL**: `GET /api/musics/{music_id}`
- **示例请求**:
  ```
  GET /api/musics/1
  ```
- **响应示例**:
  ```json
  {
    "success": true,
    "data": {
      "id": 1,
      "title": "歌曲标题",
      "artist": "艺术家",
      "album": "专辑名",
      "duration": 213.45,
      "genre": "流派",
      "year": 2022,
      "track_number": 1,
      "created_at": "2023-10-08T10:30:00"
    }
  }
  ```

#### 3. 搜索音乐

- **URL**: `GET /api/search`
- **参数**:
  - `q` (必需) - 搜索关键词
  - `page` (可选, 默认: 1) - 页码
  - `per_page` (可选, 默认: 10, 最大: 50) - 每页数量
- **示例请求**:
  ```
  GET /api/search?q=周杰伦&page=1&per_page=10
  ```
- **响应示例**:
  ```json
  {
    "success": true,
    "data": {
      "musics": [...],
      "pagination": {
        "current_page": 1,
        "per_page": 10,
        "total_count": 5,
        "total_pages": 1
      }
    }
  }
  ```

#### 4. 获取音乐库统计信息

- **URL**: `GET /api/stats`
- **示例请求**:
  ```
  GET /api/stats
  ```
- **响应示例**:
  ```json
  {
    "success": true,
    "data": {
      "total_musics": 100,
      "total_artists": 20,
      "total_duration_seconds": 12345.67,
      "total_duration_formatted": "03:25:45"
    }
  }
  ```

#### 5. 主页信息

- **URL**: `GET /`
- **示例请求**:
  ```
  GET /
  ```

## 环境变量

- [MUSIC_DIRECTORY](file://d:\拐杖\music-backend\app.py#L8-L8) - 音乐文件所在目录路径（默认为 `./music_files`）

## 项目结构

```
music-backend/
├── app.py              # Flask 应用主文件
├── models.py           # 数据模型定义
├── music_processor.py  # 音乐文件处理器
├── music_files/        # 音乐文件存放目录（需手动创建）
└── README.md           # 项目说明文档
```

## 使用示例

### JavaScript (Fetch API)

```javascript
// 获取音乐列表
fetch('http://127.0.0.1:5000/api/musics?page=1&per_page=10')
  .then(response => response.json())
  .then(data => console.log(data));

// 搜索音乐
fetch('http://127.0.0.1:5000/api/search?q=周杰伦')
  .then(response => response.json())
  .then(data => console.log(data));
```

### Python (requests)

```python
import requests

# 获取音乐列表
response = requests.get('http://127.0.0.1:5000/api/musics', params={'page': 1, 'per_page': 10})
data = response.json()
print(data)

# 搜索音乐
response = requests.get('http://127.0.0.1:5000/api/search', params={'q': '周杰伦'})
data = response.json()
print(data)
```

## 错误处理

- `404 Not Found` - 请求的资源不存在
- `500 Internal Server Error` - 服务器内部错误
- 所有错误响应都遵循统一格式：
  ```json
  {
    "success": false,
    "error": "错误信息"
  }
  ```

## 开发

### 添加新功能

1. 在 [models.py](file://d:\拐杖\music-backend\models.py) 中定义新的数据模型
2. 在 [music_processor.py](file://d:\拐杖\music-backend\music_processor.py) 中添加相应的处理逻辑
3. 在 [app.py](file://d:\拐杖\music-backend\app.py) 中添加新的路由和控制器

### 配置说明

本项目已在 Flask 配置中设置了 `JSON_AS_ASCII = False`，确保中文字符能正确显示。

## 许可证

MIT License