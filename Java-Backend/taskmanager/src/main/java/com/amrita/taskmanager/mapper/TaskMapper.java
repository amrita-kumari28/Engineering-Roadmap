package com.amrita.taskmanager.mapper;

import com.amrita.taskmanager.model.Task;
import com.amrita.taskmanager.dto.TaskRequestDTO;
import com.amrita.taskmanager.dto.TaskResponseDTO;

import org.springframework.stereotype.Component;

@Component
public class TaskMapper {

    public Task toModel(TaskRequestDTO dto) {

        Task task = new Task();

        task.setTitle(dto.title());
        task.setDescription(dto.description());
        task.setCompleted(dto.completed());

        return task;
    }

    public TaskResponseDTO toDTO(Task task) {

        return new TaskResponseDTO(
            task.getId(),
            task.getTitle(),
            task.getDescription(),
            task.isCompleted()
        );
    }

    public void updateModel(Task task, TaskRequestDTO dto) {

        task.setTitle(dto.title());
        task.setDescription(dto.description());
        task.setCompleted(dto.completed());
    }
}
