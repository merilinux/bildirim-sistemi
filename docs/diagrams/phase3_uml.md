# Faz 3 — Behavioral Patterns UML Diyagramı

## Observer Pattern

```mermaid
classDiagram
    class EventListener {
        <<abstract>>
        +update(event, data)* void
    }
    
    class EventManager {
        -_listeners: dict
        +subscribe(event, listener) void
        +unsubscribe(event, listener) void
        +notify(event, data) void
    }
    
    class LogListener {
        -logs: list
        +update(event, data) void
    }
    
    class StatisticsListener {
        -stats: dict
        +update(event, data) void
        +get_report() str
    }
    
    class RetryAlertListener {
        -alerts: list
        +update(event, data) void
    }
    
    EventListener <|-- LogListener
    EventListener <|-- StatisticsListener
    EventListener <|-- RetryAlertListener
    EventManager o-- EventListener : manages
    
    note for StatisticsListener "⭐ OCP: Bu sınıf mevcut kodu\nhiç değiştirmeden eklendi"
    note for RetryAlertListener "⭐ OCP: Bu da mevcut kodu\nhiç değiştirmeden eklendi"
```

## Strategy Pattern

```mermaid
classDiagram
    class RetryStrategy {
        <<abstract>>
        +get_delay(attempt)* float
    }
    
    class ImmediateRetryStrategy {
        +get_delay(attempt) float
    }
    
    class ExponentialBackoffStrategy {
        -base_delay: float
        +get_delay(attempt) float
    }
    
    class FixedIntervalStrategy {
        -interval: float
        +get_delay(attempt) float
    }
    
    class PriorityStrategy {
        <<abstract>>
        +determine_priority(message, recipient)* str
    }
    
    class DefaultPriorityStrategy {
        +determine_priority(message, recipient) str
    }
    
    class KeywordPriorityStrategy {
        -URGENT_KEYWORDS: list
        +determine_priority(message, recipient) str
    }
    
    class VIPPriorityStrategy {
        -vip_list: list
        +determine_priority(message, recipient) str
    }
    
    RetryStrategy <|-- ImmediateRetryStrategy
    RetryStrategy <|-- ExponentialBackoffStrategy
    RetryStrategy <|-- FixedIntervalStrategy
    
    PriorityStrategy <|-- DefaultPriorityStrategy
    PriorityStrategy <|-- KeywordPriorityStrategy
    PriorityStrategy <|-- VIPPriorityStrategy
    
    note for RetryStrategy "Strategy: Runtime'da\ndeğiştirilebilir algoritmalar"
```

## Template Method Pattern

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
        +validate() "@" kontrolü
        +format_message() "HTML formatı"
        +do_send() "SMTP gönderimi"
    }
    
    class SMSChannel {
        +validate() "+" kontrolü
        +format_message() "160 karakter sınırı"
        +do_send() "API gönderimi"
    }
    
    class PushChannel {
        +validate() "token kontrolü"
        +format_message() "JSON formatı"
        +do_send() "Push API gönderimi"
    }
    
    NotificationChannel <|-- EmailChannel
    NotificationChannel <|-- SMSChannel
    NotificationChannel <|-- PushChannel
    
    note for NotificationChannel "Template Method:\nexecute() = validate() → format_message() → do_send()\nİskelet sabit, adımlar değişken"
```
