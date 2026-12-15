package com.amrita.taskmanager.exception;

import com.amrita.taskmanager.dto.ErrorResponse;
import jakarta.servlet.http.HttpServletRequest;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

import java.time.Instant;
import java.util.HashMap;
import java.util.Map;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(TaskNotFoundException.class)
    public ResponseEntity<ErrorResponse> handleTaskNotFound(
            TaskNotFoundException exception,
            HttpServletRequest request) {

        ErrorResponse error = new ErrorResponse(
            Instant.now(),
            404,
            "Not Found",
            exception.getMessage(),
            request.getRequestURI(),
            Map.of()
        );

        return ResponseEntity
            .status(HttpStatus.NOT_FOUND)
            .body(error);
    }

    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ResponseEntity<ErrorResponse> handleValidation(
            MethodArgumentNotValidException exception,
            HttpServletRequest request) {

        Map<String, String> fieldErrors = new HashMap<>();

        exception.getBindingResult()
            .getFieldErrors()
            .forEach(fieldError ->
                fieldErrors.put(
                    fieldError.getField(),
                    fieldError.getDefaultMessage()
                )
            );

        ErrorResponse error = new ErrorResponse(
            Instant.now(),
            400,
            "Validation Failed",
            "Request contains invalid fields",
            request.getRequestURI(),
            fieldErrors
        );

        return ResponseEntity.badRequest().body(error);
    }
}
