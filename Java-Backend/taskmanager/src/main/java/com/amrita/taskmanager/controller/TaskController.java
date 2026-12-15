package com.amrita.taskmanager.controller;

import com.amrita.taskmanager.dto.TaskRequestDTO;
import com.amrita.taskmanager.dto.TaskResponseDTO;
import com.amrita.taskmanager.service.TaskService;
import com.amrita.taskmanager.dto.TaskStatsDTO;

import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;
import org.springframework.http.HttpStatus;

import jakarta.validation.Valid;

import java.util.List;

@RestController
@RequestMapping("/api/tasks")
public class TaskController {

    private final TaskService service;

    public TaskController(TaskService service) {
        this.service = service;
    }

    // 1. Get all tasks
    @GetMapping
    public List<TaskResponseDTO> getAllTasks() {

        return service.getAllTasks();
    }

    // 2. Create task
    @PostMapping
public ResponseEntity<TaskResponseDTO> createTask(
        @Valid @RequestBody TaskRequestDTO request) {

    return ResponseEntity
        .status(HttpStatus.CREATED)
        .body(service.createTask(request));
}

    // 3. Get task by ID
    @GetMapping("/{id}")
public ResponseEntity<TaskResponseDTO> getTaskById(
        @PathVariable Long id) {

    return ResponseEntity.ok(service.getTaskById(id));
}

    // 4. Count tasks
    @GetMapping("/count")
    public long getCount() {

        return service.getCount();
    }

    // 5. Get completed tasks
    @GetMapping("/completed")
    public List<TaskResponseDTO> getCompletedTasks() {

        return service.getCompletedTasks();
    }

    // 6. Get incomplete tasks
    @GetMapping("/incomplete")
    public List<TaskResponseDTO> getIncompleteTasks() {

        return service.getIncompleteTasks();
    }

    // 7. Search tasks
    @GetMapping("/search")
    public List<TaskResponseDTO> searchTasks(
            @RequestParam("title") String title) {

        return service.searchTasks(title);
    }

    // 8. Update task
    @PutMapping("/{id}")
public ResponseEntity<TaskResponseDTO> updateTask(
        @PathVariable Long id,
        @Valid @RequestBody TaskRequestDTO request) {

    return ResponseEntity.ok(service.updateTask(id, request));
}

    // 9. Mark task as completed
    @PatchMapping("/{id}/complete")
public ResponseEntity<TaskResponseDTO> completeTask(
        @PathVariable Long id) {

    return ResponseEntity.ok(service.completeTask(id));
}

    // 10. Delete task
    @DeleteMapping("/{id}")
public ResponseEntity<Void> deleteTask(
        @PathVariable Long id) {

    service.deleteTask(id);

    return ResponseEntity.noContent().build();
}

    @GetMapping("/stats")
    public TaskStatsDTO getTaskStats() {
        return service.getTaskStats();
    }

    @GetMapping("/search/native")
public List<TaskResponseDTO> searchTasksNative(
        @RequestParam String title) {

    return service.searchTasksNative(title);
}
}
