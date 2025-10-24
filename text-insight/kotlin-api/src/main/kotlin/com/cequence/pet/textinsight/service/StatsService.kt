package com.cequence.pet.textinsight.service

import com.cequence.pet.textinsight.model.StatsResponse
import org.springframework.stereotype.Service
import java.time.Duration
import java.time.Instant
import java.util.concurrent.ConcurrentHashMap
import java.util.concurrent.atomic.AtomicLong
import kotlin.math.roundToLong

@Service
class StatsService {
    
    private val startTime = Instant.now()
    private val totalRequests = AtomicLong(0)
    private val classificationCounts = ConcurrentHashMap<String, AtomicLong>()
    private val processingTimes = mutableListOf<Long>()
    
    /**
     * Record a classification request
     */
    fun recordRequest(classifiers: List<String>, processingTimeMs: Long) {
        totalRequests.incrementAndGet()
        
        classifiers.forEach { classifier ->
            classificationCounts
                .computeIfAbsent(classifier) { AtomicLong(0) }
                .incrementAndGet()
        }
        
        synchronized(processingTimes) {
            processingTimes.add(processingTimeMs)
            // Keep only last 1000 entries
            if (processingTimes.size > 1000) {
                processingTimes.removeAt(0)
            }
        }
    }
    
    /**
     * Get statistics
     */
    fun getStats(): StatsResponse {
        val uptime = Duration.between(startTime, Instant.now())
        val uptimeStr = formatDuration(uptime)
        
        val avgProcessingTime = synchronized(processingTimes) {
            if (processingTimes.isEmpty()) 0.0
            else processingTimes.average()
        }
        
        val counts = classificationCounts.mapValues { it.value.get() }
        
        return StatsResponse(
            totalRequests = totalRequests.get(),
            classificationCounts = counts,
            averageProcessingTimeMs = avgProcessingTime,
            uptime = uptimeStr
        )
    }
    
    private fun formatDuration(duration: Duration): String {
        val days = duration.toDays()
        val hours = duration.toHours() % 24
        val minutes = duration.toMinutes() % 60
        val seconds = duration.seconds % 60
        
        return buildString {
            if (days > 0) append("${days}d ")
            if (hours > 0) append("${hours}h ")
            if (minutes > 0) append("${minutes}m ")
            append("${seconds}s")
        }
    }
}

