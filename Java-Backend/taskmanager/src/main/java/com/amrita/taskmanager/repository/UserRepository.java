package com.amrita.taskmanager.repository;

import com.amrita.taskmanager.model.User;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.jpa.repository.EntityGraph;

import java.util.List;

public interface UserRepository
        extends JpaRepository<User, Long> {

    @Query("""
        SELECT DISTINCT u
        FROM User u
        LEFT JOIN FETCH u.tasks
        """)
    List<User> findAllWithTasks();

    @EntityGraph(attributePaths = {"tasks"})
@Query("SELECT u FROM User u")
List<User> findAllWithTaskGraph();
}