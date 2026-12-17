package com.amrita.taskmanager.service;

import com.amrita.taskmanager.dto.UserTasksDTO;
import com.amrita.taskmanager.model.User;
import com.amrita.taskmanager.model.Task;
import com.amrita.taskmanager.repository.UserRepository;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.ArrayList;
import java.util.List;

@Service
public class QueryPerformanceService {

    private final UserRepository userRepository;

    public QueryPerformanceService(
            UserRepository userRepository) {

        this.userRepository = userRepository;
    }

    @Transactional(readOnly = true)
    public List<UserTasksDTO> getUsersWithTasksSlow() {

        return toDTOList(userRepository.findAll());
    }

    @Transactional(readOnly = true)
    public List<UserTasksDTO> getUsersWithTasksFast() {

        return toDTOList(userRepository.findAllWithTasks());
    }

    @Transactional(readOnly = true)
    public List<UserTasksDTO> getUsersWithTaskGraph() {

        return toDTOList(userRepository.findAllWithTaskGraph());
    }

    private List<UserTasksDTO> toDTOList(List<User> users) {

        List<UserTasksDTO> result = new ArrayList<>();

        for (User user : users) {

            List<String> taskTitles = new ArrayList<>();

            for (Task task : user.getTasks()) {
                taskTitles.add(task.getTitle());
            }

            result.add(new UserTasksDTO(
                user.getId(),
                user.getName(),
                taskTitles
            ));
        }

        return result;
    }
}