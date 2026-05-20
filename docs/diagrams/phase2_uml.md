# Faz 2 — Structural Patterns UML Diyagramı

## Decorator Pattern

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
    
    class NotificationDecorator {
        #_channel: NotificationChannel
        +validate(recipient, message) void
        +format_message(message) str
        +do_send(recipient, message) bool
        +get_channel_name() str
    }
    
    class LoggingDecorator {
        -_logs: list
        +do_send(recipient, message) bool
        +get_logs() list
    }
    
    class EncryptionDecorator {
        +format_message(message) str
    }
    
    NotificationChannel <|-- NotificationDecorator
    NotificationDecorator <|-- LoggingDecorator
    NotificationDecorator <|-- EncryptionDecorator
    NotificationDecorator o-- NotificationChannel : wraps
    
    note for NotificationDecorator "Decorator: Aynı arayüzü uygular\nve bir kanalı sarmalar"
```

## Facade Pattern

```mermaid
classDiagram
    class NotificationFacade {
        -config: Config
        -event_manager: EventManager
        -_default_retry_strategy: RetryStrategy
        -_history: list
        +send(channel_type, recipient, message, encrypt, retry_strategy) bool
        +subscribe(event, listener) void
        +set_retry_strategy(strategy) void
        +get_history() list
        +get_statistics() dict
    }
    
    class NotificationChannelFactory {
        <<abstract>>
    }
    
    class Config {
        <<singleton>>
    }
    
    class LoggingDecorator
    class EncryptionDecorator
    class EventManager
    class RetryStrategy {
        <<abstract>>
    }
    
    NotificationFacade --> NotificationChannelFactory : uses
    NotificationFacade --> Config : uses
    NotificationFacade --> LoggingDecorator : applies
    NotificationFacade --> EncryptionDecorator : applies
    NotificationFacade --> EventManager : uses
    NotificationFacade --> RetryStrategy : uses
    
    note for NotificationFacade "Facade: Tüm alt sistemleri\ntek bir arayüz arkasında birleştirir"
```
