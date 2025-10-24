package com.cequence.pet.textinsight.controller

import com.cequence.pet.textinsight.model.ClassifyRequest
import com.cequence.pet.textinsight.model.ClassifyResponse
import com.cequence.pet.textinsight.model.ErrorResponse
import com.cequence.pet.textinsight.model.StatsResponse
import com.cequence.pet.textinsight.service.MLService
import com.cequence.pet.textinsight.service.StatsService
import jakarta.validation.Valid
import kotlinx.coroutines.runBlocking
import mu.KotlinLogging
import org.springframework.http.HttpStatus
import org.springframework.http.ResponseEntity
import org.springframework.web.bind.annotation.*

private val logger = KotlinLogging.logger {}

@RestController
@RequestMapping("/api")
class ClassificationController(
    private val mlService: MLService,
    private val statsService: StatsService
) {
    
    @PostMapping("/classify")
    fun classifyText(@Valid @RequestBody request: ClassifyRequest): ResponseEntity<Any> = runBlocking {
        val startTime = System.currentTimeMillis()
        
        try {
            logger.info { "Classification request: text length=${request.text.length}, classifiers=${request.classifiers}" }
            
            // Call ML service
            val results = mlService.classifyText(request.text, request.classifiers)
            
            val processingTime = System.currentTimeMillis() - startTime
            
            // Record stats
            statsService.recordRequest(request.classifiers, processingTime)
            
            val response = ClassifyResponse(
                text = request.text,
                results = results,
                processingTimeMs = processingTime
            )
            
            logger.info { "Classification completed in ${processingTime}ms" }
            
            ResponseEntity.ok(response)
            
        } catch (e: Exception) {
            logger.error(e) { "Error processing classification request" }
            
            val errorResponse = ErrorResponse(
                error = "ClassificationError",
                message = e.message ?: "Unknown error occurred"
            )
            
            ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(errorResponse)
        }
    }
    
    @GetMapping("/stats")
    fun getStats(): ResponseEntity<StatsResponse> {
        val stats = statsService.getStats()
        return ResponseEntity.ok(stats)
    }
    
    @GetMapping("/health")
    fun health(): ResponseEntity<Map<String, Any>> = runBlocking {
        val mlHealthy = mlService.isHealthy()
        
        val health = mapOf(
            "status" to if (mlHealthy) "UP" else "DOWN",
            "service" to "text-insight-api",
            "mlService" to if (mlHealthy) "UP" else "DOWN"
        )
        
        val status = if (mlHealthy) HttpStatus.OK else HttpStatus.SERVICE_UNAVAILABLE
        
        ResponseEntity.status(status).body(health)
    }
}

