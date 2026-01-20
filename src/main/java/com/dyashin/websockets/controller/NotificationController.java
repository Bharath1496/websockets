package com.dyashin.websockets.controller;

import com.dyashin.websockets.config.EventInChat;
import lombok.RequiredArgsConstructor;
import org.springframework.messaging.handler.annotation.MessageMapping;
import org.springframework.messaging.handler.annotation.SendTo;
import org.springframework.messaging.simp.SimpMessageSendingOperations;
import org.springframework.stereotype.Controller;

@Controller
@RequiredArgsConstructor
public class NotificationController {

    private final SimpMessageSendingOperations messagingTemplate;
    private final EventInChat eventInChat;

    @MessageMapping("/sendMessage")
    @SendTo("/topic/notifications")
    public String sendMessage(String message){
        System.out.println("message : "+message);
        return message;
    }

    @MessageMapping("/sendPrivate")
    public void sendPrivate(String sessionId) {
        if (eventInChat.getSessionIds().contains(sessionId)) {
            messagingTemplate.convertAndSendToUser(
                    sessionId,
                    "/queue/private",
                    "private message to session: " + sessionId
            );
        } else {
            System.out.println("Session not found: " + sessionId);
        }
    }
}