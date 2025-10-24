package com.cequence.pet.textinsight.model

import jakarta.validation.constraints.NotBlank
import jakarta.validation.constraints.Size

/**
 * Request to classify text
 */
data class ClassifyRequest(
    @field:NotBlank(message = "Text cannot be blank")
    @field:Size(min = 1, max = 5000, message = "Text must be between 1 and 5000 characters")
    val text: String,
    
    val classifiers: List<String> = listOf("sentiment", "spam", "toxicity")
)

/**
 * Classification result
 */
data class ClassifyResponse(
    val text: String,
    val results: Map<String, ClassificationResult>,
    val processingTimeMs: Long
)

/**
 * Individual classification result
 */
data class ClassificationResult(
    val label: String,
    val confidence: Double,
    val scores: Map<String, Double>? = null
)

/**
 * ML Service Response - Sentiment
 */
data class SentimentResponse(
    val label: String,
    val confidence: Double,
    val scores: Map<String, Double>,
    val processingTimeMs: Int? = null
)

/**
 * ML Service Response - Spam/Toxicity
 */
data class SimpleClassificationResponse(
    val label: String,
    val confidence: Double,
    val processingTimeMs: Int? = null
)

/**
 * ML Service Request
 */
data class MLRequest(
    val text: String
)

/**
 * Statistics response
 */
data class StatsResponse(
    val totalRequests: Long,
    val classificationCounts: Map<String, Long>,
    val averageProcessingTimeMs: Double,
    val uptime: String
)

/**
 * Error response
 */
data class ErrorResponse(
    val error: String,
    val message: String,
    val timestamp: Long = System.currentTimeMillis()
)

