const socket = io();

// Di versi lengkap, Pygame akan mengirim HTTP request ke Flask untuk mem-broadcast stats
// Saat ini dashboard siap menerima event WebSocket
socket.on('update_stats', (data) => {
    document.getElementById('likes').innerText = data.likes;
    document.getElementById('followers').innerText = data.followers;
    document.getElementById('score').innerText = data.score;
});
