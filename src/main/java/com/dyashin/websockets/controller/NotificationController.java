package com.dyashin.websockets.controller;

import com.dyashin.websockets.config.EventInChat;
import com.dyashin.websockets.dto.ChatMessage;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.messaging.handler.annotation.MessageMapping;
import org.springframework.messaging.handler.annotation.Payload;
import org.springframework.messaging.handler.annotation.SendTo;
import org.springframework.messaging.simp.SimpMessageHeaderAccessor;
import org.springframework.messaging.simp.SimpMessageSendingOperations;
import org.springframework.messaging.simp.stomp.StompCommand;
import org.springframework.messaging.simp.stomp.StompHeaderAccessor;
import org.springframework.stereotype.Controller;

@Controller
@RequiredArgsConstructor
@Slf4j
public class NotificationController {

    private final SimpMessageSendingOperations messagingTemplate;
    private final EventInChat eventInChat;

    /*accept message from app/sendMessage and deliver it into Queue topic/python .
     *method is used for handle request comming from pyhton script
     *
     * @param String
     *
     * @return String
     */

    @MessageMapping("/sendMessage")
    @SendTo("/topic/python")
    public String sendMessage(String message) {
        log.info("NotificationController:Sending message");
        System.out.println("message : " + message);
        return message;
    }

    /*
     *method is used to register the user and send the message as user joined
     *
     * @param ChatMessage, SimpMessageHeaderAccessor
     *
     * @return ChatMessage
     */
    @MessageMapping("/chat.register")
    @SendTo("/topic/js")
    public ChatMessage register(@Payload ChatMessage chatMessage, SimpMessageHeaderAccessor headerAccessor) {
        log.info("NotificationController:register()");
        headerAccessor.getSessionAttributes().put("username", chatMessage.getSender());
        return chatMessage;
    }

    /*
     *method is used to get message from /app/chat.send and send to /topic.js
     *this method is used to interact with the js script
     *
     * @param ChatMessage
     *
     * @return ChatMessage
     */

    @MessageMapping("/chat.send")
    @SendTo("/topic/js")
    public ChatMessage sendMessage(@Payload ChatMessage chatMessage) {
        log.info("NotificationController:SendMessage()");
        log.info("chatMessage : " + chatMessage);
        return chatMessage;
    }


    @MessageMapping("/sendPrivate")
    public void sendPrivate(String sessionId) {

        System.out.println("PRIVATE target session = " + sessionId);

        if (eventInChat.getSessionIds().contains(sessionId)) {

            var accessor = StompHeaderAccessor.create(StompCommand.MESSAGE);
            accessor.setSessionId(sessionId);
            accessor.setLeaveMutable(true);

            messagingTemplate.convertAndSendToUser(
                    sessionId,
                    "/queue/private",
                    "private message to session: " + sessionId,
                    accessor.getMessageHeaders()
            );

        } else {
            System.out.println("Session not found: " + sessionId);
        }
    }


}