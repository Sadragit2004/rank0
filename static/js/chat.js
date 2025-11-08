document.addEventListener('DOMContentLoaded', function() {

    // Helper function to get CSRF token
    function getCookie(name) {
        const value = `; ${document.cookie}`;
        const parts = value.split(`; ${name}=`);
        if (parts.length === 2) return parts.pop().split(';').shift();
    }

    // DOM Elements
    const chatToggle = document.getElementById('chatToggle');
    const chatModal = document.getElementById('chatModal');
    const chatClose = document.getElementById('chatClose');
    const chatBox = document.getElementById('chatBox');
    const messageInput = document.getElementById('messageInput');
    const sendButton = document.getElementById('sendButton');
    const messageSound = document.getElementById('messageSound');

    // If the chat HTML doesn't exist on the page, do nothing.
    // این کد از بروز خطا در صفحاتی که ویجت چت را ندارند جلوگیری می‌کند
    if (!chatToggle || !chatModal) {
        return;
    }

    // State variables
    let lastAdminMessageCount = 0;
    let isFirstLoad = true;

    // Default welcome messages array
    const defaultWelcomeMessages = [
        "سلام وقت شریف تون بخیر",
        "چطور میتونم کمک تون کنم؟",
        "تیم رنک صفر اماده ای پاسخگویی هست"
    ];

    // Function to display welcome messages
    function displayWelcomeMessages() {
        chatBox.innerHTML = ''; // Clear previous content
        defaultWelcomeMessages.forEach((text, index) => {
            setTimeout(() => {
                const messageDiv = document.createElement('div');
                messageDiv.className = 'message message-admin';
                const timeString = new Date().toLocaleTimeString('fa-IR', { hour: '2-digit', minute: '2-digit' });
                messageDiv.innerHTML = `
          <div class="message-sender">پشتیبانی</div>
          <div class="message-content">${text}</div>
          <div class="message-time">${timeString}</div>
        `;
                chatBox.appendChild(messageDiv);
                chatBox.scrollTop = chatBox.scrollHeight;
            }, index * 500);
        });
    }

    // Function to play sound
    function playMessageSound() {
        messageSound.currentTime = 0;
        messageSound.play().catch(e => console.log('Audio playback error:', e));
    }

    // Function to send a message
    function sendMessage() {
        const text = messageInput.value.trim();
        if (!text) return;

        sessionStorage.setItem('chat_welcomed', 'true');

        fetch('/chat/send/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken'),
            },
            body: JSON.stringify({ text })
        }).then(() => {
            messageInput.value = '';
            isFirstLoad = true;
            fetchMessages();
        });
    }

    // Function to fetch messages
    function fetchMessages() {
        if (sessionStorage.getItem('chat_welcomed') !== 'true') {
            return;
        }
        fetch('/chat/messages/')
            .then(res => res.json())
            .then(messages => {
                const adminMessages = messages.filter(msg => msg.is_from_admin);
                if (!isFirstLoad && adminMessages.length > lastAdminMessageCount) {
                    playMessageSound();
                }
                lastAdminMessageCount = adminMessages.length;

                if (messages.length !== chatBox.children.length || isFirstLoad) {
                    chatBox.innerHTML = '';
                    messages.forEach(msg => {
                        const messageDiv = document.createElement('div');
                        messageDiv.className = `message ${msg.is_from_admin ? 'message-admin' : 'message-user'}`;
                        const timeString = new Date().toLocaleTimeString('fa-IR', { hour: '2-digit', minute: '2-digit' });
                        messageDiv.innerHTML = `
              <div class="message-sender">${msg.is_from_admin ? 'پشتیبانی' : 'شما'}</div>
              <div class="message-content">${msg.text}</div>
              <div class="message-time">${timeString}</div>
            `;
                        chatBox.appendChild(messageDiv);
                    });
                    chatBox.scrollTop = chatBox.scrollHeight;
                }
                isFirstLoad = false;
            });
    }

    // --- Event Listeners ---
    chatToggle.addEventListener('click', () => {
        chatToggle.style.animation = 'none';
        chatModal.classList.toggle('active');

        if (chatModal.classList.contains('active')) {
            messageSound.play().then(() => {
                messageSound.pause();
                messageSound.currentTime = 0;
            }).catch(() => {});

            if (sessionStorage.getItem('chat_welcomed') !== 'true') {
                displayWelcomeMessages();
            } else {
                isFirstLoad = true;
                fetchMessages();
            }
        }
    });

    chatClose.addEventListener('click', () => {
        chatModal.classList.remove('active');
    });

    sendButton.addEventListener('click', sendMessage);
    messageInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendMessage();
    });

    // --- Interval ---
    setInterval(() => {
        if (chatModal.classList.contains('active')) {
            fetchMessages();
        }
    }, 3000);

});