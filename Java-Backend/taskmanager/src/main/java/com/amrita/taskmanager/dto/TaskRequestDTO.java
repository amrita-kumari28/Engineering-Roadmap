package com.amrita.taskmanager.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;

public record TaskRequestDTO(

    @NotBlank(message = "Title is required")
    String title,

    @Size(
        max = 255,
        message = "Description cannot exceed 255 characters"
    )
    String description,

    boolean completed

) {}