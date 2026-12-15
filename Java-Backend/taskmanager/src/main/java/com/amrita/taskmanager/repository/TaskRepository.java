package com.amrita.taskmanager.repository;

import com.amrita.taskmanager.dto.TaskResponseDTO;
import com.amrita.taskmanager.model.Task;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;

import java.util.List;

public interface TaskRepository
        extends JpaRepository<Task, Long> {

    // Derived query
    List<Task> findByTitleContainingIgnoreCase(String title);

    // JPQL query
    @Query("SELECT COUNT(t) FROM Task t WHERE t.completed = true")
    long countCompletedTasks();

    // Native SQL query
    @Query(
        value = """
            SELECT * FROM tasks
            WHERE title ILIKE CONCAT('%', :keyword, '%')
            """,
        nativeQuery = true
    )
    List<Task> searchTitleNative(
        @Param("keyword") String keyword
    );
}
