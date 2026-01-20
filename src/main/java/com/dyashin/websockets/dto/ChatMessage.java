package com.dyashin.websockets.dto;

import com.dyashin.websockets.enums.MessageType;
import lombok.*;

@Getter
@Setter
@AllArgsConstructor
@NoArgsConstructor
@Builder
@ToString
public class ChatMessage {
    private String content;
    private String sender;
    private MessageType type;
}
