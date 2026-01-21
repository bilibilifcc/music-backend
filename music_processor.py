import os
from mutagen.mp3 import MP3
from mutagen.id3 import ID3
from mutagen.flac import FLAC
from mutagen.easyid3 import EasyID3
from typing import List, Optional
from models import MusicInfo


class MusicProcessor:
    """音乐文件信息处理器"""
    
    SUPPORTED_FORMATS = ['.mp3', '.flac', '.m4a', '.wav', '.ogg']
    
    @staticmethod
    def get_duration(file_path: str) -> float:
        """获取音频文件持续时间"""
        try:
            if file_path.lower().endswith('.mp3'):
                audio = MP3(file_path)
                return audio.info.length if audio else 0
            elif file_path.lower().endswith('.flac'):
                audio = FLAC(file_path)
                return audio.info.length if audio else 0
            else:
                # 对于其他格式，暂时返回0
                return 0
        except Exception:
            return 0
    
    @staticmethod
    def extract_metadata(file_path: str) -> dict:
        """从音频文件中提取元数据"""
        metadata = {
            'title': 'Unknown',
            'artist': 'Unknown',
            'album': 'Unknown',
            'genre': None,
            'year': None,
            'track_number': None
        }
        
        try:
            ext = os.path.splitext(file_path)[1].lower()
            
            if ext == '.mp3':
                # 处理MP3文件
                try:
                    tags = ID3(file_path)
                    metadata['title'] = str(tags.get('TIT2', 'Unknown'))
                    metadata['artist'] = str(tags.get('TPE1', 'Unknown'))
                    metadata['album'] = str(tags.get('TALB', 'Unknown'))
                    
                    # 获取其他元数据
                    if tags.get('TCON'):
                        metadata['genre'] = str(tags.get('TCON')[0])
                    if tags.get('TDRC'):
                        year_str = str(tags.get('TDRC'))
                        if year_str.isdigit():
                            metadata['year'] = int(year_str)
                    if tags.get('TRCK'):
                        track_str = str(tags.get('TRCK'))
                        if track_str.split('/')[0].isdigit():
                            metadata['track_number'] = int(track_str.split('/')[0])
                except:
                    # 如果ID3读取失败，尝试EasyID3
                    try:
                        audio = EasyID3(file_path)
                        metadata['title'] = audio.get('title', ['Unknown'])[0]
                        metadata['artist'] = audio.get('artist', ['Unknown'])[0]
                        metadata['album'] = audio.get('album', ['Unknown'])[0]
                        
                        if 'genre' in audio:
                            metadata['genre'] = audio['genre'][0]
                        if 'date' in audio:
                            date_str = audio['date'][0]
                            if date_str.isdigit():
                                metadata['year'] = int(date_str)
                        if 'tracknumber' in audio:
                            track_str = audio['tracknumber'][0]
                            if track_str.split('/')[0].isdigit():
                                metadata['track_number'] = int(track_str.split('/')[0])
                    except:
                        pass
                        
            elif ext == '.flac':
                # 处理FLAC文件
                try:
                    audio = FLAC(file_path)
                    metadata['title'] = audio.get('title', ['Unknown'])[0] if 'title' in audio else 'Unknown'
                    metadata['artist'] = audio.get('artist', ['Unknown'])[0] if 'artist' in audio else 'Unknown'
                    metadata['album'] = audio.get('album', ['Unknown'])[0] if 'album' in audio else 'Unknown'
                    
                    if 'genre' in audio:
                        metadata['genre'] = audio['genre'][0]
                    if 'date' in audio:
                        date_str = audio['date'][0]
                        if date_str.isdigit():
                            metadata['year'] = int(date_str)
                    if 'tracknumber' in audio:
                        track_str = audio['tracknumber'][0]
                        if track_str.isdigit():
                            metadata['track_number'] = int(track_str)
                except:
                    pass
            
            # 清理元数据值
            for key, value in metadata.items():
                if isinstance(value, str):
                    metadata[key] = value.strip() or 'Unknown'
                    
        except Exception as e:
            print(f"Error reading metadata from {file_path}: {e}")
        
        return metadata
    
    @classmethod
    def scan_music_directory(cls, directory_path: str) -> List[MusicInfo]:
        """扫描目录中的所有音乐文件"""
        music_list = []
        music_id = 1
        
        for root, dirs, files in os.walk(directory_path):
            for file in files:
                if os.path.splitext(file)[1].lower() in cls.SUPPORTED_FORMATS:
                    file_path = os.path.join(root, file)
                    
                    # 提取元数据
                    metadata = cls.extract_metadata(file_path)
                    
                    # 创建MusicInfo对象
                    music_info = MusicInfo(
                        id=music_id,
                        title=metadata['title'],
                        artist=metadata['artist'],
                        album=metadata['album'],
                        duration=cls.get_duration(file_path),
                        file_path=file_path,
                        genre=metadata['genre'],
                        year=metadata['year'],
                        track_number=metadata['track_number']
                    )
                    
                    music_list.append(music_info)
                    music_id += 1
        
        return music_list