package com.cequence.pet.textinsight.service

import com.cequence.pet.textinsight.model.*
import mu.KotlinLogging
import org.springframework.stereotype.Service
import org.springframework.web.reactive.function.client.WebClient
import org.springframework.web.reactive.function.client.awaitBody
import org.springframework.web.reactive.function.client.awaitExchange
import kotlinx.coroutines.async
import kotlinx.coroutines.coroutineScope
import java.time.Duration

private val logger = KotlinLogging.logger {}

@Service
class MLService(
    private val mlWebClient: WebClient
) {
    
    /**
     * Call ML service for sentiment analysis
     */
    suspend fun predictSentiment(text: String): ClassificationResult {
        return try {
            val response = mlWebClient
                .post()
                .uri("/predict/sentiment")
                .bodyValue(MLRequest(text))
                .awaitExchange { clientResponse ->
                    if (clientResponse.statusCode().is2xxSuccessful) {
                        clientResponse.awaitBody<SentimentResponse>()
                    } else {
                        logger.error { "ML service returned error: ${clientResponse.statusCode()}" }
                        throw RuntimeException("ML service error: ${clientResponse.statusCode()}")
                    }
                }
            
            ClassificationResult(
                label = response.label,
                confidence = response.confidence,
                scores = response.scores
            )
        } catch (e: Exception) {
            logger.error(e) { "Error calling ML service for sentiment prediction" }
            throw e
        }
    }
    
    /**
     * Call ML service for spam detection
     */
    suspend fun predictSpam(text: String): ClassificationResult {
        return try {
            val response = mlWebClient
                .post()
                .uri("/predict/spam")
                .bodyValue(MLRequest(text))
                .awaitExchange { clientResponse ->
                    if (clientResponse.statusCode().is2xxSuccessful) {
                        clientResponse.awaitBody<SimpleClassificationResponse>()
                    } else {
                        logger.error { "ML service returned error: ${clientResponse.statusCode()}" }
                        throw RuntimeException("ML service error: ${clientResponse.statusCode()}")
                    }
                }
            
            ClassificationResult(
                label = response.label,
                confidence = response.confidence
            )
        } catch (e: Exception) {
            logger.error(e) { "Error calling ML service for spam prediction" }
            throw e
        }
    }
    
    /**
     * Call ML service for toxicity detection
     */
    suspend fun predictToxicity(text: String): ClassificationResult {
        return try {
            val response = mlWebClient
                .post()
                .uri("/predict/toxicity")
                .bodyValue(MLRequest(text))
                .awaitExchange { clientResponse ->
                    if (clientResponse.statusCode().is2xxSuccessful) {
                        clientResponse.awaitBody<SimpleClassificationResponse>()
                    } else {
                        logger.error { "ML service returned error: ${clientResponse.statusCode()}" }
                        throw RuntimeException("ML service error: ${clientResponse.statusCode()}")
                    }
                }
            
            ClassificationResult(
                label = response.label,
                confidence = response.confidence
            )
        } catch (e: Exception) {
            logger.error(e) { "Error calling ML service for toxicity prediction" }
            throw e
        }
    }
    
    /**
     * Call multiple classifiers in parallel using coroutines
     */
    suspend fun classifyText(text: String, classifiers: List<String>): Map<String, ClassificationResult> = coroutineScope {
        val results = mutableMapOf<String, ClassificationResult>()
        
        // Launch classifiers in parallel
        val jobs = classifiers.map { classifier ->
            async {
                when (classifier.lowercase()) {
                    "sentiment" -> "sentiment" to predictSentiment(text)
                    "spam" -> "spam" to predictSpam(text)
                    "toxicity" -> "toxicity" to predictToxicity(text)
                    else -> {
                        logger.warn { "Unknown classifier: $classifier" }
                        null
                    }
                }
            }
        }
        
        // Collect results
        jobs.forEach { job ->
            val result = job.await()
            if (result != null) {
                results[result.first] = result.second
            }
        }
        
        results
    }
    
    /**
     * Check if ML service is healthy
     */
    suspend fun isHealthy(): Boolean {
        return try {
            mlWebClient
                .get()
                .uri("/health")
                .retrieve()
                .awaitExchange { response ->
                    response.statusCode().is2xxSuccessful
                }
        } catch (e: Exception) {
            logger.error(e) { "ML service health check failed" }
            false
        }
    }
}

