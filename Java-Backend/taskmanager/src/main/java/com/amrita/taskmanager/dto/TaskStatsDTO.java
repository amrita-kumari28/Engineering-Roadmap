package com.amrita.taskmanager.dto;

public record TaskStatsDTO(long totalTasks, long completedTasks, long incompleteTasks, double completionPercentage) {
    
}
