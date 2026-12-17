package com.amrita.taskmanager.model;

import jakarta.persistence.Entity;
import jakarta.persistence.Table;
import jakarta.persistence.Id;
import jakarta.persistence.Index;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.FetchType;

@Entity
@Table(
    name = "tasks",
    indexes = {
        @Index(
            name = "idx_tasks_user_id",
            columnList = "user_id"
        ),
        @Index(
            name = "idx_tasks_category_id",
            columnList = "category_id"
        ),
        @Index(
            name = "idx_tasks_user_completed",
            columnList = "user_id, completed"
        )
    }
)
public class Task {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String title;
    private String description;
    private boolean completed;

    public Task(){

    }

    public Task( Long id, String title, String description, boolean completed){
        this.id=id;
        this.title=title;
        this.description=description;
        this.completed=completed;
    }

    public Long getId(){
        return id;
    }

    public void setId(Long id){
        this.id=id;
    }
    
    public String getTitle(){
        return title;
    }

    public void setTitle(String title){
        this.title=title;
    }

    public String getDescription(){
        return description;
    }

    public void setDescription(String description){
        this.description=description;
    }

    public boolean isCompleted(){
        return completed;
    }

    public void setCompleted(boolean completed){
        this.completed=completed;
    }

    //user task relationship
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "user_id")
    private User user;

    //category task relationship
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "category_id")
    private Category category;

    public User getUser(){
        return user;
    }

    public void setUser(User user){
        this.user=user;
    }

    public Category getCategory(){
        return category;
    }

    public void setCategory(Category category){
        this.category=category;
    }
}
