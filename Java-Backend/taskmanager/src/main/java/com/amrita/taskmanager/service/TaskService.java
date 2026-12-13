
package com.amrita.taskmanager.service;

import com.amrita.taskmanager.model.Task;
import com.amrita.taskmanager.repository.TaskRepository;
import com.amrita.taskmanager.dto.TaskRequestDTO;
import com.amrita.taskmanager.dto.TaskResponseDTO;
import com.amrita.taskmanager.dto.TaskStatsDTO;
import com.amrita.taskmanager.mapper.TaskMapper;
import com.amrita.taskmanager.dto.TaskStatsDTO;

import org.springframework.stereotype.Service;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.Locale;

@Service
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
    public TaskResponseDTO createTask(TaskRequestDTO dto) {

        Task task = mapper.toModel(dto);

        Task savedTask = repository.save(task);

        return mapper.toDTO(savedTask);
    }

    // 3. Get task by ID
    public Optional<TaskResponseDTO> getTaskById(Long id) {
        Optional<Task> task = repository.findById(id);
        if (task.isPresent()) {
            return Optional.of(mapper.toDTO(task.get()));
        }
        return Optional.empty();
        //return repository.findById(id).map(mapper::toDTO);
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

        List<TaskResponseDTO> result = new ArrayList<>();

        for (Task task : repository.findAll()) {

            if (task.getTitle() != null &&
                task.getTitle().toLowerCase(Locale.ROOT)
                    .contains(title.toLowerCase(Locale.ROOT))) {

                result.add(mapper.toDTO(task));
            }
        }

        return result;
    }

    // 8. Update task
    public Optional<TaskResponseDTO> updateTask(
            Long id, TaskRequestDTO dto) {

        Optional<Task> existingTask = repository.findById(id);

        if (existingTask.isEmpty()) {
            return Optional.empty();
        }

        Task task = existingTask.get();

        mapper.updateModel(task, dto);

        Task updatedTask = repository.save(task);

        return Optional.of(mapper.toDTO(updatedTask));
    }

    // 9. Mark task as completed
    public Optional<TaskResponseDTO> completeTask(Long id) {

        Optional<Task> existingTask = repository.findById(id);

        if (existingTask.isEmpty()) {
            return Optional.empty();
        }

        Task task = existingTask.get();

        task.setCompleted(true);

        Task updatedTask = repository.save(task);

        return Optional.of(mapper.toDTO(updatedTask));
    }

    // 10. Delete task
    public boolean deleteTask(Long id) {

        Optional<Task> task=repository.findById(id);
        if(task.isEmpty()){
            return false;
        }
        repository.delete(task.get());
        return true;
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
    public TaskStatsDTO getTaskStats(){
        List<Task> tasks=repository.findAll(); // find all records
        long totalTasks=tasks.size();
        long completedTasks=0;
        for(Task task:tasks){
            if(task.isCompleted()){
                completedTasks++;
            }
        }
        long incompleteTasks= totalTasks-completedTasks;
        double completePercentage=0.0;
        if(totalTasks!=0){
            completePercentage=((double)completedTasks/totalTasks)*100;
        }
        return new TaskStatsDTO(totalTasks,completedTasks,incompleteTasks,completePercentage);
    }
}


