from datetime import datetime
from dataclasses import dataclass
from typing import Optional


@dataclass
class MusicInfo:
    """音乐信息数据类"""
    id: int
    title: str
    artist: str
    album: str
    duration: float  # 持续时间(秒)
    file_path: str
    genre: Optional[str] = None
    year: Optional[int] = None
    track_number: Optional[int] = None
    created_at: datetime = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.utcnow()
    
    def to_dict(self):
        """转换为字典格式"""
        return {
            'id': self.id,
            'title': self.title,
            'artist': self.artist,
            'album': self.album,
            'duration': self.duration,
            'genre': self.genre,
            'year': self.year,
            'track_number': self.track_number,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }