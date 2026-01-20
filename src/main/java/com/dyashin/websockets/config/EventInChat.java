package com.dyashin.websockets.config;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.context.event.EventListener;
import org.springframework.messaging.simp.SimpMessageSendingOperations;
import org.springframework.messaging.simp.stomp.StompHeaderAccessor;
import org.springframework.stereotype.Component;
import org.springframework.web.socket.messaging.SessionConnectedEvent;
import org.springframework.web.socket.messaging.SessionDisconnectEvent;

import java.util.Set;
import java.util.concurrent.ConcurrentHashMap;

@Component
@RequiredArgsConstructor
@Slf4j
public class EventInChat {

    //used for communication operation with queue
    private final SimpMessageSendingOperations messagingTemplate;
    //map used to store all the session id - extracted from the StompHeaderAccessor
    private final Set<String> sessionIds = ConcurrentHashMap.newKeySet();

    /*
     *send a notification message to all the subscribers of a queue when connected
     *
     * @param SessionConnectEvent - event will be triggerd when a session enters these event
     *
     * @return void
     */
    @EventListener
    public void onConnect(SessionConnectedEvent event) {
        log.info("EventInChat:onConnect()");
        var accessor = StompHeaderAccessor.wrap(event.getMessage());
        var sessionId = accessor.getSessionId();
        sessionIds.add(sessionId);

        System.out.println("CONNECTED => " + sessionId);
        messagingTemplate.convertAndSend("/topic/notifications", "User connected: " + sessionId);
    }

    /*
     *send a notification message to all the subscribers of a queue when disconnected
     *
     * @param SessionDisconectEvent - event will be triggerd when a session leave these event
     *
     * @return void
     */


    @EventListener
    public void onDisconnect(SessionDisconnectEvent event) {
        log.info("EventInChat:onDisconnect()");
        var accessor = StompHeaderAccessor.wrap(event.getMessage());
        var sessionId = accessor.getSessionId();
        sessionIds.remove(sessionId);

        System.out.println("DISCONNECTED => " + sessionId);
        messagingTemplate.convertAndSend("/topic/notifications", "User disconnected: " + sessionId);
    }

    public Set<String> getSessionIds() {
        return sessionIds;
    }
}
