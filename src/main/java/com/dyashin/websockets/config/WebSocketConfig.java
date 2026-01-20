package com.dyashin.websockets.config;

import lombok.extern.slf4j.Slf4j;
import org.springframework.context.annotation.Configuration;
import org.springframework.messaging.simp.config.MessageBrokerRegistry;
import org.springframework.messaging.simp.stomp.StompClientSupport;
import org.springframework.web.socket.config.annotation.EnableWebSocketMessageBroker;
import org.springframework.web.socket.config.annotation.StompEndpointRegistry;
import org.springframework.web.socket.config.annotation.WebSocketMessageBrokerConfigurer;

@Configuration
@EnableWebSocketMessageBroker
@Slf4j
public class WebSocketConfig implements WebSocketMessageBrokerConfigurer {

    /*
     *provideing implementation to configure a message brocker -inmemory
     *
     * @param MessageBrokerRegistry
     *
     * @return void
     */
    @Override
    public void configureMessageBroker(MessageBrokerRegistry registry) {
        log.info("WebSocketConfig::configureMessageBroker()");
        registry.enableSimpleBroker("/topic");
        registry.setApplicationDestinationPrefixes("/app");
        registry.setUserDestinationPrefix("/user");
    }

    /*
     *Configure StompEndpoints for communication for client side
     *
     * @param StompEndpointRegistry
     *
     * @return void
     */
    @Override
    public void registerStompEndpoints(StompEndpointRegistry registry) {
        log.info("WebSocketConfig::registerStompEndpoints()");
        // for pyhton script
        registry.addEndpoint("/ws").setAllowedOrigins("*");
        //for js script
        registry.addEndpoint("/ws-sockjs").setAllowedOrigins("http://localhost:63342").withSockJS();
    }

}

