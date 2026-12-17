package com.amrita.taskmanager.dto;

import java.util.List;

public record UserTasksDTO(Long userId,String name,List<String> tasks) {
    
}
