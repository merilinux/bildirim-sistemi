"""
Kullanıcı modeli.
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class User:
    """Bildirim alıcısı kullanıcı."""
    user_id: str
    name: str
    email: str = ""
    phone: str = ""
    device_token: str = ""
    preferences: dict = field(default_factory=dict)
    
    def get_contact(self, channel_type: str) -> str:
        """Kanal tipine göre iletişim bilgisini döndürür."""
        contacts = {
            "email": self.email,
            "sms": self.phone,
            "push": self.device_token
        }
        return contacts.get(channel_type, "")
