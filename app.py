from flask import Flask, jsonify, request
from music_processor import MusicProcessor
from models import MusicInfo
import os

app = Flask(__name__)

# 配置音乐文件存储路径
MUSIC_DIRECTORY = os.environ.get('MUSIC_DIRECTORY', './music_files')

class MusicService:
    """音乐服务类，管理音乐列表"""
    
    def __init__(self):
        self.music_list = []
        self.load_music_list()
    
    def load_music_list(self):
        """加载音乐列表"""
        print(f"Scanning music directory: {MUSIC_DIRECTORY}")
        if os.path.exists(MUSIC_DIRECTORY):
            self.music_list = MusicProcessor.scan_music_directory(MUSIC_DIRECTORY)
            print(f"Found {len(self.music_list)} music files")
        else:
            print(f"Music directory does not exist: {MUSIC_DIRECTORY}")
    
    def get_paginated_music(self, page: int = 1, per_page: int = 10) -> dict:
        """获取分页音乐列表"""
        total_count = len(self.music_list)
        start_index = (page - 1) * per_page
        end_index = start_index + per_page
        
        paginated_list = self.music_list[start_index:end_index]
        
        return {
            'musics': [music.to_dict() for music in paginated_list],
            'pagination': {
                'current_page': page,
                'per_page': per_page,
                'total_count': total_count,
                'total_pages': (total_count + per_page - 1) // per_page
            }
        }

# 初始化音乐服务
music_service = MusicService()

@app.route('/api/musics', methods=['GET'])
def get_musics():
    """获取音乐列表接口，支持分页"""
    try:
        # 获取分页参数
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        # 限制每页最大数量为50
        per_page = min(per_page, 50)
        
        if page < 1:
            page = 1
        if per_page < 1:
            per_page = 10
        
        # 获取分页数据
        result = music_service.get_paginated_music(page, per_page)
        
        return jsonify({
            'success': True,
            'data': result
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/musics/<int:music_id>', methods=['GET'])
def get_music_by_id(music_id: int):
    """根据ID获取单个音乐信息"""
    try:
        music = next((m for m in music_service.music_list if m.id == music_id), None)
        
        if not music:
            return jsonify({
                'success': False,
                'error': 'Music not found'
            }), 404
        
        return jsonify({
            'success': True,
            'data': music.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/search', methods=['GET'])
def search_musics():
    """搜索音乐"""
    try:
        query = request.args.get('q', '').strip().lower()
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        if not query:
            return jsonify({
                'success': False,
                'error': 'Search query is required'
            }), 400
        
        # 过滤音乐列表
        filtered_musics = [
            music for music in music_service.music_list
            if query in music.title.lower() or 
               query in music.artist.lower() or 
               query in music.album.lower()
        ]
        
        # 分页处理
        total_count = len(filtered_musics)
        start_index = (page - 1) * per_page
        end_index = start_index + per_page
        
        paginated_list = filtered_musics[start_index:end_index]
        
        result = {
            'musics': [music.to_dict() for music in paginated_list],
            'pagination': {
                'current_page': page,
                'per_page': per_page,
                'total_count': total_count,
                'total_pages': (total_count + per_page - 1) // per_page
            }
        }
        
        return jsonify({
            'success': True,
            'data': result
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """获取音乐库统计信息"""
    total_musics = len(music_service.music_list)
    
    # 统计艺术家数量
    artists = set(music.artist for music in music_service.music_list)
    total_artists = len(artists)
    
    # 计算总时长
    total_duration = sum(music.duration for music in music_service.music_list)
    
    stats = {
        'total_musics': total_musics,
        'total_artists': total_artists,
        'total_duration_seconds': total_duration,
        'total_duration_formatted': f"{int(total_duration // 3600):02d}:{int((total_duration % 3600) // 60):02d}:{int(total_duration % 60):02d}"
    }
    
    return jsonify({
        'success': True,
        'data': stats
    }), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'error': 'Endpoint not found'
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'success': False,
        'error': 'Internal server error'
    }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)