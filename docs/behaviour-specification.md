1. Task Creation

TC_001: Create a valid task
user opens the task creation form
When the user enters a valid title and submits
Then a new task should be created
And the task should appear in the task list.

TC_002: Reject an empty title
user opens the task creation form
When the user submits an empty title
Then a validation error should appear
And no task should be created...

TC_003: Reject whitespace-only titles
user opens the task creation form
When the user enters only spaces
Then the application should reject the title
And no task should be created.

TC_004: Reject titles exceeding 200 characters
user enters a title longer than 200 characters
When the form is submitted
Then a validation error should appear
And the task should not be saved.

2. Task Editing

TC_005: Edit an existing task
task already exists
When the user updates its title or description
Then the updated information should be saved
And displayed correctly.

3. Task Status

TC_006: Mark a task completed
pending task exists
When the user marks it completed
Then its status should change to completed.

TC_007: Mark a task pending
completed task exists
When the user marks it pending
Then its status should change to pending.

4. Task Deletion

TC_008: Delete an existing task
task exists
When the user deletes it
Then the task should be removed
And should no longer appear in the task list.

5. Task Search

TC_009: Search by title
multiple tasks exist
When the user searches using a task title
Then matching tasks should be displayed.

TC_010: Search by description
multiple tasks exist
When the user searches using description text
Then matching tasks should be displayed.

TC_011: Case-insensitive search
task named "Testing Django" exists
When the user searches for "testing django"
Then the task should appear in the results.

6. Task Filtering

TC_012: Filter completed tasks
completed and pending tasks exist
When the completed filter is selected
Then only completed tasks should be displayed.

TC_013: Filter pending tasks
completed and pending tasks exist
When the pending filter is selected
Then only pending tasks should be displayed.

7. Error Handling

TC_014: Access a nonexisted task
requested task ID does not exist
When the user opens its detail or edit URL
Then the application should return HTTP 404.

8. Task Listing

TC_016: Display tasks newest first
multiple tasks exist
When the task list is opened
Then the newest task should appear first.

TC_017: Display an empty state
no tasks match the selected criteria
When the task list is displayed
Then an appropriate empty-state message
should be shown.