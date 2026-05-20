# Faz 1 — Creational Patterns UML Diyagramı

## Factory Method Pattern

```mermaid
classDiagram
    class NotificationChannel {
        <<abstract>>
        +execute(recipient, message) bool
        +validate(recipient, message)* void
        +format_message(message)* str
        +do_send(recipient, message)* bool
        +get_channel_name()* str
    }
    
    class EmailChannel {
        -config: Config
        +validate(recipient, message) void
        +format_message(message) str
        +do_send(recipient, message) bool
        +get_channel_name() str
    }
    
    class SMSChannel {
        -config: Config
        -MAX_LENGTH: int
        +validate(recipient, message) void
        +format_message(message) str
        +do_send(recipient, message) bool
        +get_channel_name() str
    }
    
    class PushChannel {
        -config: Config
        +validate(recipient, message) void
        +format_message(message) str
        +do_send(recipient, message) bool
        +get_channel_name() str
    }
    
    class NotificationChannelFactory {
        <<abstract>>
        +create_channel()* NotificationChannel
    }
    
    class EmailChannelFactory {
        +create_channel() NotificationChannel
    }
    
    class SMSChannelFactory {
        +create_channel() NotificationChannel
    }
    
    class PushChannelFactory {
        +create_channel() NotificationChannel
    }
    
    NotificationChannel <|-- EmailChannel
    NotificationChannel <|-- SMSChannel
    NotificationChannel <|-- PushChannel
    
    NotificationChannelFactory <|-- EmailChannelFactory
    NotificationChannelFactory <|-- SMSChannelFactory
    NotificationChannelFactory <|-- PushChannelFactory
    
    EmailChannelFactory ..> EmailChannel : creates
    SMSChannelFactory ..> SMSChannel : creates
    PushChannelFactory ..> PushChannel : creates
```

## Singleton Pattern

```mermaid
classDiagram
    class Config {
        -_instance: Config$
        -_initialized: bool$
        -_settings: dict
        +__new__() Config
        +__init__() void
        -_load_defaults() void
        +get(key, default) any
        +set(key, value) void
        +get_all() dict
        +reset()$ void
    }
    
    EmailChannel --> Config : uses
    SMSChannel --> Config : uses
    PushChannel --> Config : uses
    
    note for Config "Singleton: __new__() her zaman\naynı instance'ı döndürür"
```
