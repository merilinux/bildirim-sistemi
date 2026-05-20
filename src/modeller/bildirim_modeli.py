"""
Bildirim modeli.
Bildirim verilerini taşıyan veri sınıfı.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class NotificationType(Enum):
    """Bildirim tipleri."""
    EMAIL = "email"
    SMS = "sms"
    PUSH = "push"


class Priority(Enum):
    """Bildirim öncelik seviyeleri."""
    LOW = "dusuk"
    NORMAL = "normal"
    HIGH = "yuksek"
    CRITICAL = "kritik"


@dataclass
class Notification:
    """Bir bildirimi temsil eden veri sınıfı."""
    recipient: str
    message: str
    notification_type: NotificationType = NotificationType.EMAIL
    priority: Priority = Priority.NORMAL
    created_at: datetime = field(default_factory=datetime.now)
    metadata: dict = field(default_factory=dict)
    
    def __str__(self):
        return (f"Notification(type={self.notification_type.value}, "
                f"to={self.recipient}, priority={self.priority.value})")
