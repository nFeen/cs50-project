document.addEventListener('DOMContentLoaded', function(){


    document.getElementById("addButton").addEventListener("click", function() {
        window.location.replace("/create");
    });


    let text = document.querySelector("#whole-page");
        text.style.transform = "translateY(0px)";


    let completeButtons = document.querySelectorAll("#complete-button");
    completeButtons.forEach(function(button) {
        button.addEventListener("click", function() {
            let task_complete = button.getAttribute("data-taskname");
            $.ajax({ 
                url: '/homepage', 
                type: 'POST',  
                data: { 'task_complete': task_complete }, 
                success: function(response) { 
                    window.location=window.location;
                }, 
                error: function(error) { 
                    console.log(error); 
                } 
            });
        });
    });

    let restoreButtons = document.querySelectorAll("#restore-button");
    restoreButtons.forEach(function(button) {
        button.addEventListener("click", function() {
            let task_restore = button.getAttribute("data-taskname");
            $.ajax({ 
                url: '/homepage', 
                type: 'POST',  
                data: { 'task_restore': task_restore }, 
                success: function(response) { 
                    window.location=window.location;
                }, 
                error: function(error) { 
                    console.log(error); 
                } 
            });
        });
    });

    let focusButtons = document.querySelectorAll("#focus-button");
    focusButtons.forEach(function(button) {
        button.addEventListener("click", function() {
            let task_focus = button.getAttribute("data-taskname");
            $.ajax({ 
                url: '/homepage', 
                type: 'POST',  
                data: { 'task_focus': task_focus }, 
                success: function(response) { 
                    window.location=window.location;
                }, 
                error: function(error) { 
                    console.log(error); 
                } 
            });
        });
    });

    let removefocusButtons = document.querySelectorAll("#removefocus-button");
    removefocusButtons.forEach(function(button) {
        button.addEventListener("click", function() {
            let task_removefocus = button.getAttribute("data-taskname");
            $.ajax({ 
                url: '/homepage', 
                type: 'POST',  
                data: { 'task_removefocus': task_removefocus }, 
                success: function(response) { 
                    window.location=window.location;
                }, 
                error: function(error) { 
                    console.log(error); 
                } 
            });
        });
    });

    let deleteButtons = document.querySelectorAll("#delete-button");
    deleteButtons.forEach(function(button) {
        button.addEventListener("click", function() {
            let task_delete = button.getAttribute("data-taskname");
            $.ajax({ 
                url: '/homepage', 
                type: 'POST',  
                data: { 'task_delete': task_delete }, 
                success: function(response) { 
                    window.location=window.location;
                }, 
                error: function(error) { 
                    console.log(error); 
                } 
            });
        });
    });

    let deletedidButtons = document.querySelectorAll("#deletedid-button");
    deletedidButtons.forEach(function(button) {
        button.addEventListener("click", function() {
            let task_deletedid = button.getAttribute("data-taskname");
            $.ajax({ 
                url: '/homepage', 
                type: 'POST',  
                data: { 'task_deletedid': task_deletedid }, 
                success: function(response) { 
                    window.location=window.location;
                }, 
                error: function(error) { 
                    console.log(error); 
                } 
            });
        });
    });

    let completefocusButtons = document.querySelectorAll("#completefocus-button");
    completefocusButtons.forEach(function(button) {
        button.addEventListener("click", function() {
            let task_completefocus = button.getAttribute("data-taskname");
            $.ajax({ 
                url: '/homepage', 
                type: 'POST',  
                data: { 'task_completefocus': task_completefocus }, 
                success: function(response) { 
                    window.location=window.location;
                }, 
                error: function(error) { 
                    console.log(error); 
                } 
            });
        });
    });

    let deletefocusButtons = document.querySelectorAll("#deletefocus-button");
    deletefocusButtons.forEach(function(button) {
        button.addEventListener("click", function() {
            let task_deletefocus = button.getAttribute("data-taskname");
            $.ajax({ 
                url: '/homepage', 
                type: 'POST',  
                data: { 'task_deletefocus': task_deletefocus }, 
                success: function(response) { 
                    window.location=window.location;
                }, 
                error: function(error) { 
                    console.log(error); 
                } 
            });
        });
    });

    let descriptionButtons = document.querySelectorAll("#description-button"); 
    descriptionButtons.forEach(function(button) {
        let flag = true;
        button.addEventListener("click", function() {
            let task_description = button.getAttribute("data-taskname");
            $.ajax({ 
                url: '/homepage', 
                type: 'POST',  
                data: { 'task_description': task_description }, 
                success: function(response) { 
                    let descriptions = document.querySelectorAll("#description-text");
                    descriptions.forEach(function(description) {
                        let task = description.getAttribute("data-taskname");
                        if (task == response['task']) {
                            if (description.style.maxHeight == "0px" || flag == true) {
                                description.style.maxHeight = description.scrollHeight + "px";
                                flag = false;
                                console.log(description.style.maxHeight)
                            }
                            else {
                                description.style.maxHeight = "0px";
                            }
                        }
                    });
                }, 
                error: function(error) { 
                    console.log(error); 
                } 
            });
        });
    });
});