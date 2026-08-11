const socket = io();
const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');

function resize() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
}
window.addEventListener('resize', resize);
resize();

// State
let score = 0;
let likes = 0;
const logsContainer = document.getElementById('logs');

// Player Object
let player = {
    x: canvas.width / 2,
    y: canvas.height / 2,
    size: 60,
    color: '#00ffcc',
    targetX: canvas.width / 2
};

// Bosses / Items
let entities = [];

// Helper: Add log
function addLog(msg) {
    const div = document.createElement('div');
    div.className = 'log-entry';
    div.innerText = msg;
    logsContainer.appendChild(div);
    if(logsContainer.children.length > 6) {
        logsContainer.removeChild(logsContainer.firstChild);
    }
}

// Update UI
function updateUI() {
    document.getElementById('ui-likes').innerText = likes;
    document.getElementById('ui-score').innerText = score;
}

// --- SOCKET EVENTS --- //
socket.on('sys_message', (data) => addLog(`🟢 ${data.msg}`));

socket.on('like', (data) => {
    likes += data.count;
    score += data.count;
    player.color = '#ffff00'; // Flash player
    setTimeout(() => player.color = '#00ffcc', 200);
    addLog(`❤️ ${data.username} sent ${data.count} likes!`);
    updateUI();
});

socket.on('follow', (data) => {
    score += 50;
    addLog(`🎉 ${data.username} FOLLOWED! (+50)`);
    updateUI();
});

socket.on('comment', (data) => {
    addLog(`💬 ${data.username}: ${data.text}`);
    if (data.text === 'left') player.targetX -= 100;
    if (data.text === 'right') player.targetX += 100;
    if (data.text === 'attack') {
        player.color = '#ff0000';
        setTimeout(() => player.color = '#00ffcc', 300);
    }
});

socket.on('gift', (data) => {
    score += data.count * 100;
    addLog(`🎁 ${data.username} sent ${data.gift_name}!`);
    updateUI();
    
    // Spawn Boss/Item
    entities.push({
        x: Math.random() * (canvas.width - 100) + 50,
        y: Math.random() * (canvas.height/2),
        size: 80,
        color: '#ff0055',
        life: 150
    });
});

// --- GAME LOOP --- //
function loop() {
    // Clear screen (Dark background)
    ctx.fillStyle = '#1a1a2e';
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // Smooth Player Movement
    player.x += (player.targetX - player.x) * 0.1;
    
    // Boundary check
    if(player.x < player.size) player.targetX = player.size;
    if(player.x > canvas.width - player.size) player.targetX = canvas.width - player.size;

    // Draw Player
    ctx.fillStyle = player.color;
    ctx.fillRect(player.x - player.size/2, player.y - player.size/2, player.size, player.size);
    ctx.fillStyle = '#fff';
    ctx.textAlign = 'center';
    ctx.font = '16px Arial';
    ctx.fillText('PLAYER', player.x, player.y - player.size/2 - 10);

    // Draw Entities (Gifts/Bosses)
    for(let i = entities.length - 1; i >= 0; i--) {
        let e = entities[i];
        ctx.fillStyle = e.color;
        ctx.beginPath();
        ctx.arc(e.x, e.y, e.size, 0, Math.PI * 2);
        ctx.fill();
        
        ctx.fillStyle = '#fff';
        ctx.fillText('BOSS', e.x, e.y + 5);

        e.life--;
        if(e.life <= 0) entities.splice(i, 1);
    }

    requestAnimationFrame(loop);
}

// Start loop
loop();
