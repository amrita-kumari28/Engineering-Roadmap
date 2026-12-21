
package com.amrita.taskmanager.service;

import com.amrita.taskmanager.model.Task;
import com.amrita.taskmanager.repository.TaskRepository;
import com.amrita.taskmanager.dto.TaskRequestDTO;
import com.amrita.taskmanager.dto.TaskResponseDTO;
import com.amrita.taskmanager.dto.TaskStatsDTO;
import com.amrita.taskmanager.mapper.TaskMapper;
import com.amrita.taskmanager.exception.TaskNotFoundException;
import org.springframework.transaction.annotation.Transactional;

import org.springframework.stereotype.Service;
import java.util.ArrayList;
import java.util.List;

@Service
@Transactional(readOnly = true)
public class TaskService {

    private final TaskRepository repository; // retrive and store tasks
    private final TaskMapper mapper;// convert between models and dtos

    public TaskService(
            TaskRepository repository,
            TaskMapper mapper) {

        this.repository = repository;
        this.mapper = mapper;
    }

    // 1. Get all tasks
    public List<TaskResponseDTO> getAllTasks() {

        return toDTOList(repository.findAll());
    }

    // 2. Create task
    @Transactional
    public TaskResponseDTO createTask(TaskRequestDTO dto) {

        Task task = mapper.toModel(dto);

        Task savedTask = repository.save(task);
        
        return mapper.toDTO(savedTask);
    }

    // 3. Get task by ID
    public TaskResponseDTO getTaskById(Long id) {
        Task task = findTaskOrThrow(id);
        return mapper.toDTO(task);
}

    // 4. Count tasks
    public long getCount() {

        return repository.count();
    }

    // 5. Get completed tasks
    public List<TaskResponseDTO> getCompletedTasks() {

        List<TaskResponseDTO> result = new ArrayList<>();

        for (Task task : repository.findAll()) {

            if (task.isCompleted()) {
                result.add(mapper.toDTO(task));
            }
        }

        return result;
    }

    // 6. Get incomplete tasks
    public List<TaskResponseDTO> getIncompleteTasks() {

        List<TaskResponseDTO> result = new ArrayList<>();

        for (Task task : repository.findAll()) {

            if (!task.isCompleted()) {
                result.add(mapper.toDTO(task));
            }
        }

        return result;
    }

    // 7. Search tasks
    public List<TaskResponseDTO> searchTasks(String title) {

    List<Task> tasks =
        repository.findByTitleContainingIgnoreCase(title);

    return toDTOList(tasks);
}

    // 8. Update task
    @Transactional
    public TaskResponseDTO updateTask(Long id, TaskRequestDTO request) {
        Task task = findTaskOrThrow(id);
        mapper.updateModel(task, request);

        return mapper.toDTO(repository.save(task));
}

    // 9. Mark task as completed
    @Transactional
    public TaskResponseDTO completeTask(Long id) {
        Task task = findTaskOrThrow(id);
        task.setCompleted(true);
        return mapper.toDTO(repository.save(task));
    }

    // 10. Delete task
    @Transactional
    public void deleteTask(Long id) {
        Task task = findTaskOrThrow(id);
        repository.delete(task);
}

    // Helper method
    private List<TaskResponseDTO> toDTOList(List<Task> tasks) {

        List<TaskResponseDTO> result = new ArrayList<>();

        for (Task task : tasks) {
            result.add(mapper.toDTO(task));
        }

        return result;
    }

    //get tasks stats
    public TaskStatsDTO getTaskStats() {
        long totalTasks = repository.count();
        long completedTasks = repository.countCompletedTasks();
        long incompleteTasks = totalTasks - completedTasks;
        double completionPercentage = totalTasks == 0? 0.0 : (double) completedTasks / totalTasks * 100;
        return new TaskStatsDTO(totalTasks,completedTasks,incompleteTasks,completionPercentage);
    }
    
    public List<TaskResponseDTO> searchTasksNative(String title) {
        return toDTOList(repository.searchTitleNative(title));
    }

    private Task findTaskOrThrow(Long id) {
        return repository.findById(id).orElseThrow(() -> new TaskNotFoundException(id));
    }
}


