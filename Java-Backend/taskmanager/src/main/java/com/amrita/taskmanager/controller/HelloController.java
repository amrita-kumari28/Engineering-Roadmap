package com.amrita.taskmanager.controller;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.bind.annotation.RequestParam;


@RestController //Registers the class as a Rest controller
public class HelloController {
    @GetMapping("/hello") // Maps HTTP GET requests for /hello to this method
    public String sayHello() {
        return "Hello Amrita! Your first Rest Api is working.";
    }
    
}
