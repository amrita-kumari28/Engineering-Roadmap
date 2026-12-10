package com.amrita.taskmanager.controller;

import com.amrita.taskmanager.model.Task;

import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;
import org.springframework.http.HttpStatus;

import java.util.ArrayList;
import java.util.List;


@RestController
@RequestMapping("/api/tasks")
public class TaskController {
    
    private final List<Task> tasks= new ArrayList<>();
    private long nextId=1;

    @GetMapping
    public List<Task> getAllTasks() {
        return tasks;
    }

    @PostMapping
    public ResponseEntity<Task> createTask(@RequestBody Task task) {
        task.setId(nextId++);
        tasks.add(task);
        return ResponseEntity.status(HttpStatus.CREATED).body(task);
    }

    @GetMapping("/{id}")
    public ResponseEntity<Task> getTaskById( @PathVariable("id") Long id){
        for(Task task: tasks){
            if(task.getId().equals(id)){
                return ResponseEntity.ok(task);
            }
        }
        return ResponseEntity.notFound().build();
    }

    @GetMapping("/count")
    public int getCount() {
        return tasks.size();
    }
    
    @GetMapping("/completed")
    public List<Task> getCompletedTasks(){
        List<Task> completeTasks=new ArrayList<>();
        for(Task task:tasks){
            if(task.isCompleted()){
                completeTasks.add(task);
            }
        }
        return completeTasks;
    }
    
    @GetMapping("/incomplete")
    public List<Task> getIncompleteTasks(){
        List<Task> incompleteTasks= new ArrayList<>();
        for(Task task:tasks){
            if(!task.isCompleted()){
                incompleteTasks.add(task);
            }
        }
        return incompleteTasks;
    }
    
    @GetMapping("/search")
    public List<Task> searchTasks(@RequestParam("title") String title){
        List<Task> matchingTasks=new ArrayList<>();
        for(Task task:tasks){
            if(task.getTitle()!= null && task.getTitle().toLowerCase().contains(title.toLowerCase())){
                matchingTasks.add(task);
            }
        }
        return matchingTasks;
    }
    
}
