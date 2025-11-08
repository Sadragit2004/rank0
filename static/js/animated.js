

// اطمینان حاصل کنید که حتماً صفحه بارگذاری کامل شده:
document.addEventListener("DOMContentLoaded", function () {
VANTA.NET({
  el: "#vanta-bg", // اطمینان از وجود این ID در عنصر مورد نظر
  color: 0x0074d9,
  backgroundColor: 0x001f3f,
  points: 15.0,
  maxDistance: 20.0,
  spacing: 17.0,
});
});





// Resize canvas to cover the full screen
canvas.width = window.innerWidth;
canvas.height = window.innerHeight;

// Particle data
const particles = [];
const maxParticles = 100;

for (let i = 0; i < maxParticles; i++) {
    particles.push({
        x: Math.random() * canvas.width,
        y: Math.random() * canvas.height,
        size: Math.random() * 2 + 1,
        dx: Math.random() - 0.5,
        dy: Math.random() - 0.5,
        color: `rgba(255, 255, 255, ${Math.random()})`,
    });
}

const animate = () => {
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Draw and move particles
    particles.forEach((particle) => {
        ctx.beginPath();
        ctx.arc(particle.x, particle.y, particle.size, 0, Math.PI * 2);
        ctx.fillStyle = particle.color;
        ctx.fill();
        ctx.closePath();

        particle.x += particle.dx;
        particle.y += particle.dy;

        // Bounce particles off walls
        if (particle.x < 0 || particle.x > canvas.width) particle.dx *= -1;
        if (particle.y < 0 || particle.y > canvas.height) particle.dy *= -1;
    });

    requestAnimationFrame(animate);
};

// Start animation
animate();