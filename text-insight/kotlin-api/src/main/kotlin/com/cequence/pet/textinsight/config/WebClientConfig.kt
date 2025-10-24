package com.cequence.pet.textinsight.config

import org.springframework.beans.factory.annotation.Value
import org.springframework.context.annotation.Bean
import org.springframework.context.annotation.Configuration
import org.springframework.web.reactive.function.client.WebClient
import java.time.Duration

@Configuration
class WebClientConfig {
    
    @Value("\${ml.service.url:http://localhost:5000}")
    private lateinit var mlServiceUrl: String
    
    @Bean
    fun mlWebClient(): WebClient {
        return WebClient.builder()
            .baseUrl(mlServiceUrl)
            .build()
    }
}

