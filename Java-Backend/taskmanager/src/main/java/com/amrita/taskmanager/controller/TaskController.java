
package com.amrita.taskmanager.controller;

import com.amrita.taskmanager.dto.TaskRequestDTO;
import com.amrita.taskmanager.dto.TaskResponseDTO;
import com.amrita.taskmanager.service.TaskService;
import com.amrita.taskmanager.dto.TaskStatsDTO;

import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;
import org.springframework.http.HttpStatus;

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
            @RequestBody TaskRequestDTO dto) {

        return ResponseEntity
                .status(HttpStatus.CREATED)
                .body(service.createTask(dto));
    }

    // 3. Get task by ID
    @GetMapping("/{id}")
    public ResponseEntity<TaskResponseDTO> getTaskById(
            @PathVariable("id") Long id) {

        return service.getTaskById(id)
                .map(ResponseEntity::ok)
                .orElseGet(() ->
                    ResponseEntity.notFound().build());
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
            @PathVariable("id") Long id,
            @RequestBody TaskRequestDTO dto) {

        return service.updateTask(id, dto)
                .map(ResponseEntity::ok)
                .orElseGet(() ->
                    ResponseEntity.notFound().build());
    }

    // 9. Mark task as completed
    @PatchMapping("/{id}/complete")
    public ResponseEntity<TaskResponseDTO> completeTask(
            @PathVariable("id") Long id) {

        return service.completeTask(id)
                .map(ResponseEntity::ok)
                .orElseGet(() ->
                    ResponseEntity.notFound().build());
    }

    // 10. Delete task
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> deleteTask(
            @PathVariable("id") Long id) {

        if (service.deleteTask(id)) {
            return ResponseEntity.noContent().build();
        }

        return ResponseEntity.notFound().build();
    }

    @GetMapping("/stats")
    public TaskStatsDTO getTaskStats() {
        return service.getTaskStats();
    }
}
