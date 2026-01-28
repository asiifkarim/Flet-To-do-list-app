# Import the flet library for building the UI
import flet as ft
# Import json for saving and loading tasks
import json
# Import os for file operations
import os
# Import time and threading for splash screen
import time
import threading
# Import datetime for reminder checking
from datetime import datetime, timedelta

# Define the main function that runs the app
def main(page: ft.Page):
    # Set the title of the app window
    page.title = "To-Do App"
    # Set the window width (for desktop)
    page.window.width = 400
    # Set the window height (for desktop)
    page.window.height = 700
    # Center align the content
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    # Add padding around the page
    page.padding = ft.Padding(top=50, left=20, right=20, bottom=20)
    # Set background color
    page.bgcolor = ft.Colors.BLUE_GREY_50
    
    # Create beautiful logo with checkmark icon
    logo = ft.Container(
        content=ft.Stack(
            controls=[
                # Outer circle (background)
                ft.Container(
                    width=120,
                    height=120,
                    border_radius=60,
                    bgcolor=ft.Colors.BLUE_400,
                ),
                # Inner circle (lighter shade)
                ft.Container(
                    width=100,
                    height=100,
                    border_radius=50,
                    bgcolor=ft.Colors.BLUE_300,
                    margin=ft.Margin(10, 10, 10, 10)
                ),
                # Checkmark icon
                ft.Container(
                    content=ft.Icon(
                        ft.Icons.CHECK_CIRCLE,
                        size=80,
                        color=ft.Colors.WHITE
                    ),
                    margin=ft.Margin(20, 20, 20, 20)
                )
            ]
        ),
        alignment=ft.Alignment(0, 0)
    )
    
    # Create splash screen
    splash_screen = ft.Container(
        content=ft.Column(
            controls=[
                # Logo
                logo,
                # App name
                ft.Text(
                    "My To-Do List",
                    size=32,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.BLUE_900
                ),
                # Tagline
                ft.Text(
                    "Organize Your Life",
                    size=16,
                    color=ft.Colors.GREY_700,
                    italic=True
                ),
                # Loading indicator
                ft.Container(height=30),
                ft.ProgressRing(
                    width=40,
                    height=40,
                    color=ft.Colors.BLUE_400
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=20
        ),
        alignment=ft.Alignment(0, 0),
        expand=True,
        bgcolor=ft.Colors.BLUE_GREY_50
    )
    
    # Define the filename for storing tasks
    TASKS_FILE = "tasks.json"
    
    # Function to load tasks from JSON file
    def load_tasks():
        # Check if the tasks file exists
        if os.path.exists(TASKS_FILE):
            try:
                # Open the file in read mode
                with open(TASKS_FILE, 'r') as f:
                    # Load and return the JSON data
                    return json.load(f)
            except:
                # Return empty list if file is corrupted
                return []
        # Return empty list if file doesn't exist
        return []
    
    # Function to save tasks to JSON file
    def save_tasks():
        # Create a list to store task data
        tasks_data = []
        # Loop through each task in the task list
        for task in task_list.controls:
            # Extract task text, completion status, priority, reminder, and notification status
            tasks_data.append({
                # Get the text from the checkbox
                "text": task.data["text"],
                # Get the checked status
                "done": task.data["done"],
                # Get the priority level
                "priority": task.data["priority"],
                # Get the reminder time
                "reminder": task.data.get("reminder", None),
                # Get notification read status
                "notification_read": task.data.get("notification_read", False)
            })
        # Open the file in write mode
        with open(TASKS_FILE, 'w') as f:
            # Write the tasks data as JSON
            json.dump(tasks_data, f)
    
    # Function to update notification badge
    def update_notification_badge():
        # Count total tasks
        total_tasks = len(task_list.controls)
        # Count completed tasks
        completed_tasks = sum(1 for task in task_list.controls if task.data["done"])
        # Count pending tasks
        pending_tasks = total_tasks - completed_tasks
        # Count unread notifications (tasks with reminders that haven't been read)
        unread_notifications = sum(1 for task in task_list.controls 
                                   if task.data.get("reminder") 
                                   and not task.data.get("done") 
                                   and not task.data.get("notification_read", False))
        
        # Update notification text with unread count
        notification_text.value = str(unread_notifications)
        # Show or hide notification badge
        notification_badge.visible = unread_notifications > 0
        # Update stats text
        stats_text.value = f"Total: {total_tasks} | Done: {completed_tasks} | Pending: {pending_tasks}"
    
    # Function to filter tasks based on search
    def filter_tasks(e):
        # Get search query and convert to lowercase
        search_query = search_input.value.lower().strip()
        
        # Loop through all tasks
        for task_container in task_list.controls:
            # Get task text from data
            task_text = task_container.data["text"].lower()
            
            # Check if search query is in task text
            if search_query == "" or search_query in task_text:
                # Show task if it matches
                task_container.visible = True
            else:
                # Hide task if it doesn't match
                task_container.visible = False
        
        # Update the page
        page.update()
    
    # Function to clear search
    def clear_search(e):
        # Clear search input
        search_input.value = ""
        # Show all tasks
        for task_container in task_list.controls:
            task_container.visible = True
        # Update the page
        page.update()
    
    # Function to get priority color
    def get_priority_color(priority):
        # Return color based on priority level
        if priority == "High":
            # Red for high priority
            return ft.Colors.RED_400
        elif priority == "Medium":
            # Orange for medium priority
            return ft.Colors.ORANGE_400
        else:
            # Green for low priority
            return ft.Colors.GREEN_400
    
    # Function to get priority icon
    def get_priority_icon(priority):
        # Return icon based on priority level
        if priority == "High":
            # Double arrow up for high priority
            return ft.Icons.KEYBOARD_DOUBLE_ARROW_UP
        elif priority == "Medium":
            # Single arrow up for medium priority
            return ft.Icons.ARROW_UPWARD
        else:
            # Arrow down for low priority
            return ft.Icons.ARROW_DOWNWARD
    
    # Function to handle checkbox changes (marking task as done/undone)
    def checkbox_changed(e):
        # Get the checkbox that was clicked
        checkbox = e.control
        # Get the parent container
        task_container = checkbox.data
        # Update the done status in container data
        task_container.data["done"] = checkbox.value
        
        # Check if the task is marked as done
        if checkbox.value:
            # Change text color to gray for completed tasks
            checkbox.label_style = ft.TextStyle(
                color=ft.Colors.GREY_500,
                # Add strikethrough decoration
                decoration=ft.TextDecoration.LINE_THROUGH
            )
        else:
            # Reset text color to default for active tasks
            checkbox.label_style = ft.TextStyle(
                color=ft.Colors.BLACK,
                # Remove strikethrough decoration
                decoration=ft.TextDecoration.NONE
            )
        # Save tasks to file
        save_tasks()
        # Update notification badge
        update_notification_badge()
        # Update the page to reflect changes
        page.update()
    
    # Function to delete a task
    def delete_task(e):
        # Get the container from button data
        task_container = e.control.data
        # Remove the task container from the task list
        task_list.controls.remove(task_container)
        # Save tasks to file
        save_tasks()
        # Update notification badge
        update_notification_badge()
        # Update the page to reflect changes
        page.update()
    
    # Function to change task priority
    def change_priority(e):
        # Get the container from button data
        task_container = e.control.data
        # Get current priority
        current_priority = task_container.data["priority"]
        
        # Cycle through priorities: Low -> Medium -> High -> Low
        if current_priority == "Low":
            new_priority = "Medium"
        elif current_priority == "Medium":
            new_priority = "High"
        else:
            new_priority = "Low"
        
        # Update priority in container data
        task_container.data["priority"] = new_priority
        
        # Update the priority button icon and color
        priority_button = task_container.content.controls[1].controls[0]
        priority_button.icon = get_priority_icon(new_priority)
        priority_button.icon_color = get_priority_color(new_priority)
        
        # Save tasks to file
        save_tasks()
        # Update the page to reflect changes
        page.update()
    
    # Function to add a new task
    def add_task(e):
        # Get the text from the input field and remove whitespace
        task_text = task_input.value.strip()
        # Get selected priority from dropdown
        priority = priority_dropdown.value
        
        # Check if the input is not empty
        if task_text:
            # Create a new task row
            create_task_row(task_text, False, priority, None)
            # Clear the input field
            task_input.value = ""
            # Reset priority to Low
            priority_dropdown.value = "Low"
            # Save tasks to file
            save_tasks()
            # Update notification badge
            update_notification_badge()
            # Update the page to reflect changes
            page.update()
    
    # Function to set reminder for a task
    def set_reminder(e):
        # Get the container from button data
        task_container = e.control.data
        
        # Get current reminder if exists
        current_reminder = task_container.data.get("reminder")
        
        # Create time input field
        time_input = ft.TextField(
            label="Time (HH:MM)",
            hint_text="14:30",
            value=current_reminder if current_reminder else "",
            width=200
        )
        
        # Create dialog first (will be populated with functions)
        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("Set Task Reminder"),
            content=None,  # Will be set below
            actions=[],  # Will be set below
            actions_alignment=ft.MainAxisAlignment.END
        )
        
        # Function to save reminder
        def save_reminder_click(e):
            # Get time from input
            time_str = time_input.value.strip()
            # Validate time format (simple check)
            if time_str and ":" in time_str:
                try:
                    # Split and validate hours and minutes
                    parts = time_str.split(":")
                    hours = int(parts[0])
                    minutes = int(parts[1])
                    if 0 <= hours <= 23 and 0 <= minutes <= 59:
                        # Update task data with reminder time
                        task_container.data["reminder"] = time_str
                        # Update reminder button to show time is set
                        reminder_button = task_container.content.controls[1].controls[1]
                        reminder_button.icon_color = ft.Colors.ORANGE_600
                        reminder_button.tooltip = f"Reminder: {time_str}"
                        # Save tasks
                        save_tasks()
                        # Close dialog
                        dialog.open = False
                        # Show snackbar notification
                        snack = ft.SnackBar(
                            content=ft.Text(f"✓ Reminder set for {time_str}"),
                            bgcolor=ft.Colors.GREEN_400
                        )
                        page.overlay.append(snack)
                        snack.open = True
                        # Update page
                        page.update()
                        return
                except:
                    pass
            
            # Show error if validation failed
            snack = ft.SnackBar(
                content=ft.Text("Please enter valid time in HH:MM format (00:00 - 23:59)"),
                bgcolor=ft.Colors.RED_400
            )
            page.overlay.append(snack)
            snack.open = True
            page.update()
        
        # Function to remove reminder
        def remove_reminder_click(e):
            # Remove reminder from task
            task_container.data["reminder"] = None
            # Reset reminder button color
            reminder_button = task_container.content.controls[1].controls[1]
            reminder_button.icon_color = ft.Colors.BLUE_400
            reminder_button.tooltip = "Set reminder"
            # Save tasks
            save_tasks()
            # Close dialog
            dialog.open = False
            # Show snackbar
            snack = ft.SnackBar(
                content=ft.Text("✓ Reminder removed"),
                bgcolor=ft.Colors.GREY_600
            )
            page.overlay.append(snack)
            snack.open = True
            # Update page
            page.update()
        
        # Function to close dialog
        def close_dialog(e):
            dialog.open = False
            page.update()
        
        # Set dialog content
        dialog.content = ft.Column(
            controls=[
                ft.Text(
                    f"Current reminder: {current_reminder}" if current_reminder else "No reminder set",
                    size=14,
                    color=ft.Colors.GREY_700
                ),
                ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
                time_input,
                ft.Text("Enter time in 24-hour format (e.g., 14:30)", size=12, color=ft.Colors.GREY_600)
            ],
            tight=True,
            spacing=10,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
        
        # Set dialog actions
        dialog.actions = [
            ft.TextButton("Cancel", on_click=close_dialog),
            ft.TextButton("Save", on_click=save_reminder_click)
        ]
        
        # Add remove button if reminder exists
        if current_reminder:
            dialog.actions.insert(0, ft.TextButton("Remove", on_click=remove_reminder_click))
        
        # Add dialog to page overlay and open it
        page.overlay.append(dialog)
        dialog.open = True
        page.update()
    
    # Function to create a task row UI element
    def create_task_row(task_text, is_done, priority, reminder):
        # Create a checkbox for the task
        task_checkbox = ft.Checkbox(
            # Set the task text as label
            label=task_text,
            # Set the initial checked state
            value=is_done,
            # Attach the checkbox change handler
            on_change=checkbox_changed,
            # Make checkbox expand to fill space
            expand=True
        )
        
        # Apply styling if task is already done
        if is_done:
            # Set gray color and strikethrough for completed tasks
            task_checkbox.label_style = ft.TextStyle(
                color=ft.Colors.GREY_500,
                decoration=ft.TextDecoration.LINE_THROUGH
            )
        
        # Create priority button
        priority_button = ft.IconButton(
            # Set priority icon
            icon=get_priority_icon(priority),
            # Set icon color based on priority
            icon_color=get_priority_color(priority),
            # Attach the priority change handler
            on_click=change_priority,
            # Make button larger for mobile
            icon_size=24,
            # Add tooltip
            tooltip=f"{priority} Priority - Tap to change"
        )
        
        # Create reminder button
        reminder_button = ft.IconButton(
            # Use alarm icon
            icon=ft.Icons.ALARM,
            # Set icon color (orange if reminder set, blue if not)
            icon_color=ft.Colors.ORANGE_600 if reminder else ft.Colors.BLUE_400,
            # Attach the set reminder handler
            on_click=set_reminder,
            # Make button larger for mobile
            icon_size=24,
            # Add tooltip
            tooltip=f"Reminder: {reminder}" if reminder else "Set reminder"
        )
        
        # Create delete button
        delete_button = ft.IconButton(
            # Use trash icon
            icon=ft.Icons.DELETE,
            # Set icon color to red
            icon_color=ft.Colors.RED_400,
            # Attach the delete handler
            on_click=delete_task,
            # Make button larger for mobile
            icon_size=24,
            # Add tooltip
            tooltip="Delete task"
        )
        
        # Create a container to hold the entire task
        task_container = ft.Container(
            # Create content with checkbox and buttons
            content=ft.Row(
                controls=[
                    # Add the checkbox
                    task_checkbox,
                    # Add buttons in a row
                    ft.Row(
                        controls=[
                            # Add priority button
                            priority_button,
                            # Add reminder button
                            reminder_button,
                            # Add delete button
                            delete_button
                        ],
                        # No spacing between buttons
                        spacing=0
                    )
                ],
                # Align items vertically centered
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                # Make row take full width
                expand=True
            ),
            # Add padding inside container
            padding=10,
            # Add border radius
            border_radius=10,
            # Set background color
            bgcolor=ft.Colors.WHITE,
            # Add border
            border=ft.Border(
                top=ft.BorderSide(1, ft.Colors.BLUE_GREY_100),
                right=ft.BorderSide(1, ft.Colors.BLUE_GREY_100),
                bottom=ft.BorderSide(1, ft.Colors.BLUE_GREY_100),
                left=ft.BorderSide(1, ft.Colors.BLUE_GREY_100)
            ),
            # Store task data
            data={
                "text": task_text,
                "done": is_done,
                "priority": priority,
                "reminder": reminder
            }
        )
        
        # Set the checkbox data reference to container
        task_checkbox.data = task_container
        # Set the priority button data reference to container
        priority_button.data = task_container
        # Set the reminder button data reference to container
        reminder_button.data = task_container
        # Set the delete button data reference to container
        delete_button.data = task_container
        
        # Add the task container to the task list
        task_list.controls.append(task_container)
    
    # Create search input field
    search_input = ft.TextField(
        # Set placeholder text
        hint_text="Search tasks...",
        # Make it expand to fill available width
        expand=True,
        # Handle text changes for real-time search
        on_change=filter_tasks,
        # Set border color
        border_color=ft.Colors.BLUE_400,
        # Make text larger for mobile
        text_size=14,
        # Add search icon as prefix
        prefix_icon=ft.Icons.SEARCH
    )
    
    # Create clear search button
    clear_search_button = ft.IconButton(
        # Use clear icon
        icon=ft.Icons.CLEAR,
        # Set icon color
        icon_color=ft.Colors.GREY_600,
        # Attach clear search handler
        on_click=clear_search,
        # Add tooltip
        tooltip="Clear search"
    )
    
    # Create search row
    search_row = ft.Row(
        controls=[
            # Add search input
            search_input,
            # Add clear button
            clear_search_button
        ],
        spacing=5
    )
    
    # Create the text input field for new tasks
    task_input = ft.TextField(
        # Set placeholder text
        hint_text="Enter a new task...",
        # Make it expand to fill available width
        expand=True,
        # Handle Enter key press to add task
        on_submit=add_task,
        # Set border color
        border_color=ft.Colors.BLUE_400,
        # Make text larger for mobile
        text_size=16
    )
    
    # Create priority dropdown
    priority_dropdown = ft.Dropdown(
        # Set width
        width=120,
        # Set options
        options=[
            ft.dropdown.Option("Low"),
            ft.dropdown.Option("Medium"),
            ft.dropdown.Option("High")
        ],
        # Set default value
        value="Low",
        # Set border color
        border_color=ft.Colors.BLUE_400,
        # Set label
        label="Priority",
        # Make text larger for mobile
        text_size=14
    )
    
    # Create the Add Task button
    add_button = ft.IconButton(
        # Set button icon
        icon=ft.Icons.ADD_CIRCLE,
        # Set icon color
        icon_color=ft.Colors.BLUE_400,
        # Attach the add task handler
        on_click=add_task,
        # Make button larger for mobile
        icon_size=40,
        # Add tooltip
        tooltip="Add task"
    )
    
    # Create a row for the input field, priority dropdown, and add button
    input_row = ft.Row(
        controls=[
            # Add the text input
            task_input,
            # Add priority dropdown
            priority_dropdown,
            # Add the button
            add_button
        ],
        # Add spacing between elements
        spacing=10
    )
    
    # Create a column to hold all tasks
    task_list = ft.Column(
        # Add spacing between tasks
        spacing=10,
        # Enable scrolling if tasks overflow
        scroll=ft.ScrollMode.AUTO,
        # Make it expand to fill available height
        expand=True
    )
    
    # Create notification badge text
    notification_text = ft.Text(
        # Initial value
        value="0",
        # Set text color to white
        color=ft.Colors.WHITE,
        # Set text size
        size=12,
        # Make text bold
        weight=ft.FontWeight.BOLD
    )
    
    # Create notification badge container
    notification_badge = ft.Container(
        # Add notification text
        content=notification_text,
        # Set background color to red
        bgcolor=ft.Colors.RED_600,
        # Make it circular
        border_radius=10,
        # Add padding
        padding=5,
        # Set minimum width
        width=24,
        # Set minimum height
        height=24,
        # Center align content
        alignment=ft.Alignment(0, 0),
        # Initially hidden
        visible=False
    )
    
    # Create stats text
    stats_text = ft.Text(
        # Initial value
        value="Total: 0 | Done: 0 | Pending: 0",
        # Set text size
        size=12,
        # Set text color
        color=ft.Colors.GREY_700,
        # Center align
        text_align=ft.TextAlign.CENTER
    )
    
    # Function to show notifications panel
    def show_notifications(e):
        # Get all tasks with reminders
        tasks_with_reminders = []
        for task_container in task_list.controls:
            reminder = task_container.data.get("reminder")
            if reminder and not task_container.data.get("done"):
                is_read = task_container.data.get("notification_read", False)
                tasks_with_reminders.append({
                    "text": task_container.data["text"],
                    "reminder": reminder,
                    "priority": task_container.data["priority"],
                    "container": task_container,
                    "is_read": is_read
                })
        
        # Sort by reminder time
        tasks_with_reminders.sort(key=lambda x: x["reminder"])
        
        # Function to mark single notification as read
        def mark_notification_read(task_container, notification_item):
            # Mark this notification as read
            task_container.data["notification_read"] = True
            # Save and update badge
            save_tasks()
            update_notification_badge()
            # Update the visual appearance of this notification item
            notification_item.bgcolor = ft.Colors.GREY_100
            # Hide the blue dot
            notification_item.content.controls[0].bgcolor = ft.Colors.TRANSPARENT
            page.update()
        
        # Function to scroll to task
        def scroll_to_task(task_container, notification_item):
            def handler(e):
                # Mark notification as read when clicked
                mark_notification_read(task_container, notification_item)
                
                # Close dialog
                notif_dialog.open = False
                page.update()
                # Clear search to show all tasks
                search_input.value = ""
                for tc in task_list.controls:
                    tc.visible = True
                # Highlight the task briefly
                original_color = task_container.bgcolor
                task_container.bgcolor = ft.Colors.YELLOW_100
                page.update()
                # Use threading to restore color after delay
                def restore_color():
                    time.sleep(0.5)
                    task_container.bgcolor = original_color
                    page.update()
                threading.Thread(target=restore_color, daemon=True).start()
            return handler
        
        # Function to clear all notifications
        def clear_all_notifications(e):
            # Remove reminders from all pending tasks
            for task_info in tasks_with_reminders:
                task_info["container"].data["reminder"] = None
                task_info["container"].data["notification_read"] = False
                # Update reminder button
                reminder_button = task_info["container"].content.controls[1].controls[1]
                reminder_button.icon_color = ft.Colors.BLUE_400
                reminder_button.tooltip = "Set reminder"
            
            # Save tasks
            save_tasks()
            # Update badge
            update_notification_badge()
            # Close dialog
            notif_dialog.open = False
            # Show confirmation
            snack = ft.SnackBar(
                content=ft.Text("✓ All notifications cleared"),
                bgcolor=ft.Colors.GREEN_400
            )
            page.overlay.append(snack)
            snack.open = True
            page.update()
        
        # Create dialog first
        notif_dialog = ft.AlertDialog(
            modal=True,
            title=ft.Row(
                controls=[
                    ft.Icon(ft.Icons.NOTIFICATIONS, color=ft.Colors.BLUE_900),
                    ft.Text("Upcoming Reminders", size=20, weight=ft.FontWeight.BOLD, expand=True)
                ],
                spacing=10
            ),
            content=None,
            actions=[
                ft.TextButton(
                    "Clear All",
                    icon=ft.Icons.CLEAR_ALL,
                    on_click=clear_all_notifications
                ) if tasks_with_reminders else None,
                ft.TextButton("Close", on_click=lambda e: [setattr(notif_dialog, 'open', False), page.update()])
            ]
        )
        
        # Remove None from actions
        notif_dialog.actions = [a for a in notif_dialog.actions if a is not None]
        
        # Create content based on reminders
        if tasks_with_reminders:
            reminder_items = []
            for task_info in tasks_with_reminders:
                # Add unread indicator
                unread_indicator = ft.Container(
                    width=8,
                    height=8,
                    border_radius=4,
                    bgcolor=ft.Colors.BLUE_600 if not task_info["is_read"] else ft.Colors.TRANSPARENT
                )
                
                # Create the notification item container
                notification_item = ft.Container(
                    content=ft.Row(
                        controls=[
                            unread_indicator,
                            ft.Icon(
                                get_priority_icon(task_info["priority"]),
                                color=get_priority_color(task_info["priority"]),
                                size=20
                            ),
                            ft.Column(
                                controls=[
                                    ft.Text(
                                        task_info["text"],
                                        size=14,
                                        weight=ft.FontWeight.BOLD,
                                        max_lines=2,
                                        overflow=ft.TextOverflow.ELLIPSIS
                                    ),
                                    ft.Text(
                                        f"⏰ {task_info['reminder']}",
                                        size=12,
                                        color=ft.Colors.GREY_700
                                    )
                                ],
                                spacing=2,
                                expand=True
                            ),
                            ft.IconButton(
                                icon=ft.Icons.ARROW_FORWARD,
                                icon_color=ft.Colors.BLUE_400,
                                tooltip="Go to task",
                                on_click=scroll_to_task(task_info["container"], None)  # Will be updated
                            )
                        ],
                        spacing=10,
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    ),
                    padding=10,
                    border_radius=8,
                    bgcolor=ft.Colors.BLUE_50 if not task_info["is_read"] else ft.Colors.GREY_100,
                    margin=ft.Margin(0, 5, 0, 5)
                )
                
                # Update the scroll_to_task handler with the notification_item reference
                notification_item.content.controls[3].on_click = scroll_to_task(task_info["container"], notification_item)
                
                reminder_items.append(notification_item)
            
            notif_dialog.content = ft.Container(
                content=ft.Column(
                    controls=reminder_items,
                    spacing=5,
                    scroll=ft.ScrollMode.AUTO
                ),
                width=400,
                height=300
            )
        else:
            notif_dialog.content = ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Icon(
                            ft.Icons.NOTIFICATIONS_OFF,
                            size=64,
                            color=ft.Colors.GREY_400
                        ),
                        ft.Text(
                            "No upcoming reminders",
                            size=16,
                            color=ft.Colors.GREY_600,
                            text_align=ft.TextAlign.CENTER
                        ),
                        ft.Text(
                            "Set reminders for your tasks to see them here",
                            size=12,
                            color=ft.Colors.GREY_500,
                            text_align=ft.TextAlign.CENTER
                        )
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10
                ),
                padding=20
            )
        
        # Add dialog to overlay and open
        page.overlay.append(notif_dialog)
        notif_dialog.open = True
        page.update()
    
    # Create header with title and notification
    header = ft.Row(
        controls=[
            # Add app title
            ft.Text(
                "My To-Do List",
                # Set title size
                size=28,
                # Make title bold
                weight=ft.FontWeight.BOLD,
                # Set title color
                color=ft.Colors.BLUE_900
            ),
            # Add notification icon with badge (clickable)
            ft.GestureDetector(
                content=ft.Stack(
                    controls=[
                        # Notification bell icon
                        ft.Icon(
                            ft.Icons.NOTIFICATIONS,
                            color=ft.Colors.BLUE_900,
                            size=32
                        ),
                        # Notification badge positioned on top right
                        ft.Container(
                            content=notification_badge,
                            alignment=ft.Alignment(1, -1)
                        )
                    ],
                    width=40,
                    height=40
                ),
                on_tap=show_notifications,
                mouse_cursor=ft.MouseCursor.CLICK
            )
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )
    
    # Create legend for priority colors
    legend = ft.Row(
        controls=[
            ft.Icon(ft.Icons.KEYBOARD_DOUBLE_ARROW_UP, color=ft.Colors.RED_400, size=16),
            ft.Text("High", size=12),
            ft.Icon(ft.Icons.ARROW_UPWARD, color=ft.Colors.ORANGE_400, size=16),
            ft.Text("Medium", size=12),
            ft.Icon(ft.Icons.ARROW_DOWNWARD, color=ft.Colors.GREEN_400, size=16),
            ft.Text("Low", size=12)
        ],
        spacing=5,
        alignment=ft.MainAxisAlignment.CENTER
    )
    
    # Load saved tasks from file
    saved_tasks = load_tasks()
    # Loop through each saved task
    for task_data in saved_tasks:
        # Create a task row for each saved task
        create_task_row(
            task_data["text"], 
            task_data["done"],
            task_data.get("priority", "Low"),  # Default to Low if not set
            task_data.get("reminder", None)  # Default to None if not set
        )
        # Restore notification read status
        if task_list.controls:
            task_list.controls[-1].data["notification_read"] = task_data.get("notification_read", False)
    
    # Update notification badge after loading tasks
    update_notification_badge()
    
    # Create the main container with title and content
    main_container = ft.Column(
        controls=[
            # Add header with notification
            header,
            # Add stats text
            stats_text,
            # Add legend
            legend,
            # Add some vertical space
            ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
            # Add search row
            search_row,
            # Add some vertical space
            ft.Divider(height=5, color=ft.Colors.TRANSPARENT),
            # Add the input row
            input_row,
            # Add some vertical space
            ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
            # Add the task list
            task_list
        ],
        # Make container expand to fill page
        expand=True,
        # Initially hidden
        visible=False
    )
    
    # Add splash screen and main container to the page
    page.add(splash_screen)
    page.add(main_container)
    
    # Function to show main app after splash
    def show_main_app():
        # Wait for 4 seconds
        time.sleep(4)
        # Hide splash and show main app
        splash_screen.visible = False
        main_container.visible = True
        page.update()
    
    # Start the timer in a separate thread
    threading.Thread(target=show_main_app, daemon=True).start()
    
    # Function to check reminders and send notifications
    def check_reminders():
        while True:
            try:
                # Get current time
                now = datetime.now()
                current_time = now.strftime("%H:%M")
                
                # Check each task for reminders
                for task_container in task_list.controls:
                    reminder = task_container.data.get("reminder")
                    task_text = task_container.data.get("text")
                    is_done = task_container.data.get("done")
                    priority = task_container.data.get("priority")
                    
                    # Only notify for pending tasks with reminders
                    if reminder and not is_done and reminder == current_time:
                        # Check if we haven't notified in the last minute
                        last_notified = task_container.data.get("last_notified", "")
                        if last_notified != current_time:
                            # Show loud visual alert
                            show_reminder_alert(task_text, reminder, priority, task_container)
                            # Mark as notified
                            task_container.data["last_notified"] = current_time
                
                # Sleep for 30 seconds before checking again
                time.sleep(30)
            except:
                # Sleep and continue on error
                time.sleep(30)
    
    # Function to show loud reminder alert
    def show_reminder_alert(task_text, reminder_time, priority, task_container):
        try:
            # Mark notification as unread (new notification)
            task_container.data["notification_read"] = False
            # Update badge to show new notification
            update_notification_badge()
            
            # Get priority color and icon
            alert_color = get_priority_color(priority)
            alert_icon = get_priority_icon(priority)
            
            # Create animated alert dialog
            alert_dialog = ft.AlertDialog(
                modal=True,
                title=ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Icon(
                                ft.Icons.ALARM,
                                color=ft.Colors.ORANGE_600,
                                size=40
                            ),
                            ft.Text(
                                "⏰ REMINDER!",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                                color=ft.Colors.ORANGE_600
                            )
                        ],
                        spacing=10,
                        alignment=ft.MainAxisAlignment.CENTER
                    ),
                    bgcolor=ft.Colors.ORANGE_50,
                    padding=15,
                    border_radius=10
                ),
                content=ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
                            ft.Row(
                                controls=[
                                    ft.Icon(
                                        alert_icon,
                                        color=alert_color,
                                        size=30
                                    ),
                                    ft.Text(
                                        f"{priority} Priority",
                                        size=14,
                                        weight=ft.FontWeight.BOLD,
                                        color=alert_color
                                    )
                                ],
                                spacing=10
                            ),
                            ft.Divider(height=5, color=ft.Colors.TRANSPARENT),
                            ft.Container(
                                content=ft.Text(
                                    task_text,
                                    size=18,
                                    weight=ft.FontWeight.BOLD,
                                    color=ft.Colors.BLACK,
                                    text_align=ft.TextAlign.CENTER
                                ),
                                bgcolor=ft.Colors.YELLOW_100,
                                padding=15,
                                border_radius=8,
                                border=ft.Border(
                                    top=ft.BorderSide(2, alert_color),
                                    right=ft.BorderSide(2, alert_color),
                                    bottom=ft.BorderSide(2, alert_color),
                                    left=ft.BorderSide(2, alert_color)
                                )
                            ),
                            ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
                            ft.Row(
                                controls=[
                                    ft.Icon(ft.Icons.ACCESS_TIME, color=ft.Colors.GREY_700, size=20),
                                    ft.Text(
                                        f"Scheduled for: {reminder_time}",
                                        size=14,
                                        color=ft.Colors.GREY_700
                                    )
                                ],
                                spacing=5,
                                alignment=ft.MainAxisAlignment.CENTER
                            )
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=5
                    ),
                    width=350
                ),
                actions=[
                    ft.Container(
                        content=ft.Row(
                            controls=[
                                ft.TextButton(
                                    "Mark as Done",
                                    icon=ft.Icons.CHECK_CIRCLE,
                                    on_click=lambda e: mark_done_from_alert(alert_dialog, task_container)
                                ),
                                ft.TextButton(
                                    "Snooze 5 min",
                                    icon=ft.Icons.SNOOZE,
                                    on_click=lambda e: snooze_reminder(alert_dialog, task_container, 5)
                                ),
                                ft.TextButton(
                                    "Dismiss",
                                    icon=ft.Icons.CLOSE,
                                    on_click=lambda e: dismiss_alert(alert_dialog),
                                    style=ft.ButtonStyle(
                                        bgcolor=ft.Colors.ORANGE_600,
                                        color=ft.Colors.WHITE
                                    )
                                )
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                        ),
                        padding=10
                    )
                ],
                actions_alignment=ft.MainAxisAlignment.CENTER
            )
            
            # Add to overlay and open
            page.overlay.append(alert_dialog)
            alert_dialog.open = True
            page.update()
            
            # Also show a snackbar for extra visibility
            snack = ft.SnackBar(
                content=ft.Text(f"⏰ REMINDER: {task_text}", weight=ft.FontWeight.BOLD),
                bgcolor=ft.Colors.ORANGE_600,
                duration=10000
            )
            page.overlay.append(snack)
            snack.open = True
            page.update()
            
        except Exception as ex:
            print(f"Error showing alert: {ex}")
    
    # Function to mark task as done from alert
    def mark_done_from_alert(dialog, task_container):
        # Mark task as done
        task_container.data["done"] = True
        # Update checkbox
        checkbox = task_container.content.controls[0]
        checkbox.value = True
        checkbox.label_style = ft.TextStyle(
            color=ft.Colors.GREY_500,
            decoration=ft.TextDecoration.LINE_THROUGH
        )
        # Save tasks
        save_tasks()
        # Update notification badge (this will decrease the counter)
        update_notification_badge()
        # Close dialog
        dialog.open = False
        # Show confirmation
        snack = ft.SnackBar(
            content=ft.Text("✓ Task marked as done!"),
            bgcolor=ft.Colors.GREEN_400
        )
        page.overlay.append(snack)
        snack.open = True
        # Force page update to refresh counter
        page.update()
    
    # Function to snooze reminder
    def snooze_reminder(dialog, task_container, minutes):
        # Calculate new reminder time
        now = datetime.now()
        new_time = now + timedelta(minutes=minutes)
        new_reminder = new_time.strftime("%H:%M")
        
        # Update task reminder
        task_container.data["reminder"] = new_reminder
        task_container.data["last_notified"] = ""  # Reset notification flag
        
        # Update reminder button
        reminder_button = task_container.content.controls[1].controls[1]
        reminder_button.tooltip = f"Reminder: {new_reminder}"
        
        # Save tasks
        save_tasks()
        
        # Close dialog
        dialog.open = False
        
        # Show confirmation
        snack = ft.SnackBar(
            content=ft.Text(f"⏰ Reminder snoozed to {new_reminder}"),
            bgcolor=ft.Colors.BLUE_400
        )
        page.overlay.append(snack)
        snack.open = True
        # Force page update
        page.update()
    
    # Function to dismiss alert
    def dismiss_alert(dialog):
        dialog.open = False
        # Force page update to ensure UI refreshes
        page.update()
    
    # Start reminder checker in background thread
    threading.Thread(target=check_reminders, daemon=True).start()

# Run the app
ft.run(main)
