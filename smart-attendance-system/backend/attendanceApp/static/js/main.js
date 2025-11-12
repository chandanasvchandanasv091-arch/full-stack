document.addEventListener('DOMContentLoaded', function() {
    const attendanceForm = document.getElementById('attendance-form');
    const attendanceList = document.getElementById('attendance-list');

    // Function to handle form submission
    attendanceForm.addEventListener('submit', function(event) {
        event.preventDefault();
        const formData = new FormData(attendanceForm);
        
        fetch('/attendance/mark/', {
            method: 'POST',
            body: formData,
            headers: {
                'X-CSRFToken': getCookie('csrftoken')
            }
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                updateAttendanceList(data.attendance);
                attendanceForm.reset();
            } else {
                alert('Error marking attendance: ' + data.error);
            }
        })
        .catch(error => console.error('Error:', error));
    });

    // Function to update the attendance list
    function updateAttendanceList(attendance) {
        const newEntry = document.createElement('li');
        newEntry.textContent = `${attendance.student_name} marked present on ${attendance.date}`;
        attendanceList.appendChild(newEntry);
    }

    // Function to get CSRF token
    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }
});