package com.amrita.taskmanager.controller;

import com.amrita.taskmanager.dto.UserTasksDTO;
import com.amrita.taskmanager.service.QueryPerformanceService;

import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/performance")
public class QueryPerformanceController {

    private final QueryPerformanceService service;

    public QueryPerformanceController(
            QueryPerformanceService service) {
        this.service = service;
    }

    @GetMapping("/slow")
    public List<UserTasksDTO> getUsersSlow() {
        return service.getUsersWithTasksSlow();
    }

    @GetMapping("/fast")
public List<UserTasksDTO> getUsersFast() {

    return service.getUsersWithTasksFast();
}
@GetMapping("/graph")
public List<UserTasksDTO> getUsersGraph() {

    return service.getUsersWithTaskGraph();
}
}