package com.amrita.taskmanager.repository;

import com.amrita.taskmanager.model.Task;
import org.springframework.stereotype.Repository;

import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

@Repository
public class InMemoryTaskRepository
        implements TaskRepository {

    private final List<Task> tasks = new ArrayList<>();

    private long nextId = 1;

    @Override
    public List<Task> findAll() {
        return new ArrayList<>(tasks);
    }

    @Override
    public Optional<Task> findById(Long id) {

        for (Task task : tasks) {
            if (task.getId().equals(id)) {
                return Optional.of(task);
            }
        }

        return Optional.empty();
    }

    @Override
    public Task save(Task task) {

        if (task.getId() == null) {
            task.setId(nextId++);
            tasks.add(task);
            return task;
        }

        for (int i = 0; i < tasks.size(); i++) {

            if (tasks.get(i).getId().equals(task.getId())) {
                tasks.set(i, task);
                return task;
            }
        }

        throw new IllegalArgumentException("Task does not exist");
    }

    @Override
    public boolean deleteById(Long id) {

        for (int i = 0; i < tasks.size(); i++) {

            if (tasks.get(i).getId().equals(id)) {
                tasks.remove(i);
                return true;
            }
        }

        return false;
    }

    @Override
    public long count() {
        return tasks.size();
    }
}
