package com.dyashin.websockets.config;

import lombok.RequiredArgsConstructor;
import org.springframework.context.event.EventListener;
import org.springframework.messaging.simp.SimpMessageSendingOperations;
import org.springframework.messaging.simp.stomp.StompHeaderAccessor;
import org.springframework.stereotype.Component;
import org.springframework.web.socket.messaging.SessionConnectedEvent;
import org.springframework.web.socket.messaging.SessionDisconnectEvent;

import java.util.Map;
import java.util.Set;
import java.util.concurrent.ConcurrentHashMap;

@Component
@RequiredArgsConstructor
public class EventInChat {

    private final SimpMessageSendingOperations messagingTemplate;

    private final Set<String> sessionIds = ConcurrentHashMap.newKeySet();

    @EventListener
    public void onConnect(SessionConnectedEvent event) {
        var accessor = StompHeaderAccessor.wrap(event.getMessage());
        var sessionId = accessor.getSessionId();
        sessionIds.add(sessionId);

        System.out.println("CONNECTED => " + sessionId);
        messagingTemplate.convertAndSend("/topic/notifications",
                "User connected: " + sessionId);
    }

    @EventListener
    public void onDisconnect(SessionDisconnectEvent event) {
        var accessor = StompHeaderAccessor.wrap(event.getMessage());
        var sessionId = accessor.getSessionId();
        sessionIds.remove(sessionId);

        System.out.println("DISCONNECTED => " + sessionId);
        messagingTemplate.convertAndSend("/topic/notifications",
                "User disconnected: " + sessionId);
    }

    public Set<String> getSessionIds() {
        return sessionIds;
    }
}
