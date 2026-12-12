import React, { useRef, useEffect } from 'react';

export const VillageHero3D: React.FC = () => {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    let animationFrameId: number;
    let width = (canvas.width = canvas.parentElement?.clientWidth || 800);
    let height = (canvas.height = canvas.parentElement?.clientHeight || 600);

    const handleResize = () => {
      if (!canvas.parentElement) return;
      width = canvas.width = canvas.parentElement.clientWidth;
      height = canvas.height = canvas.parentElement.clientHeight;
    };
    window.addEventListener('resize', handleResize);

    // Node entities
    const nodes = [
      { id: 'ai', label: 'AI Intelligence Core', x: 0.5, y: 0.42, r: 28, color: '#06B6D4', glow: '#22D3EE' },
      { id: 'village', label: 'Village Ecosystem', x: 0.22, y: 0.28, r: 18, color: '#10B981', glow: '#34D399' },
      { id: 'entrepreneur', label: 'Rural Business', x: 0.32, y: 0.68, r: 20, color: '#F59E0B', glow: '#FBBF24' },
      { id: 'supplier', label: 'Hyperlocal Suppliers', x: 0.72, y: 0.26, r: 17, color: '#3B82F6', glow: '#60A5FA' },
      { id: 'investor', label: 'Impact Capital', x: 0.80, y: 0.62, r: 19, color: '#EC4899', glow: '#F472B6' },
      { id: 'scheme', label: 'Govt Schemes', x: 0.50, y: 0.82, r: 18, color: '#8B5CF6', glow: '#A78BFA' },
    ];

    const connections = [
      { from: 0, to: 1, speed: 0.015 },
      { from: 0, to: 2, speed: 0.02 },
      { from: 0, to: 3, speed: 0.018 },
      { from: 0, to: 4, speed: 0.016 },
      { from: 0, to: 5, speed: 0.022 },
      { from: 1, to: 2, speed: 0.012 },
      { from: 2, to: 3, speed: 0.014 },
      { from: 2, to: 4, speed: 0.015 },
      { from: 2, to: 5, speed: 0.017 },
    ];

    let t = 0;
    const particles = Array.from({ length: 45 }, () => ({
      connIdx: Math.floor(Math.random() * connections.length),
      progress: Math.random(),
      speed: 0.003 + Math.random() * 0.005,
      size: 2.5 + Math.random() * 2
    }));

    const render = () => {
      t += 0.02;
      ctx.clearRect(0, 0, width, height);

      // Draw subtle background grid
      ctx.strokeStyle = 'rgba(82, 183, 136, 0.06)';
      ctx.lineWidth = 1;
      const step = 45;
      for (let x = 0; x < width; x += step) {
        ctx.beginPath();
        ctx.moveTo(x, 0);
        ctx.lineTo(x, height);
        ctx.stroke();
      }
      for (let y = 0; y < height; y += step) {
        ctx.beginPath();
        ctx.moveTo(0, y);
        ctx.lineTo(width, y);
        ctx.stroke();
      }

      // Draw connections
      connections.forEach((conn) => {
        const n1 = nodes[conn.from];
        const n2 = nodes[conn.to];
        const x1 = n1.x * width;
        const y1 = n1.y * height + Math.sin(t + conn.from) * 4;
        const x2 = n2.x * width;
        const y2 = n2.y * height + Math.sin(t + conn.to) * 4;

        const grad = ctx.createLinearGradient(x1, y1, x2, y2);
        grad.addColorStop(0, n1.color + '44');
        grad.addColorStop(1, n2.color + '44');

        ctx.strokeStyle = grad;
        ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.moveTo(x1, y1);
        ctx.lineTo(x2, y2);
        ctx.stroke();
      });

      // Draw pulsing particles along connections
      particles.forEach((p) => {
        p.progress += p.speed;
        if (p.progress > 1) p.progress = 0;

        const conn = connections[p.connIdx];
        const n1 = nodes[conn.from];
        const n2 = nodes[conn.to];
        const x1 = n1.x * width;
        const y1 = n1.y * height + Math.sin(t + conn.from) * 4;
        const x2 = n2.x * width;
        const y2 = n2.y * height + Math.sin(t + conn.to) * 4;

        const px = x1 + (x2 - x1) * p.progress;
        const py = y1 + (y2 - y1) * p.progress;

        ctx.fillStyle = '#67E8F9';
        ctx.shadowColor = '#06B6D4';
        ctx.shadowBlur = 10;
        ctx.beginPath();
        ctx.arc(px, py, p.size, 0, Math.PI * 2);
        ctx.fill();
        ctx.shadowBlur = 0;
      });

      // Draw Nodes
      nodes.forEach((n, idx) => {
        const nx = n.x * width;
        const ny = n.y * height + Math.sin(t + idx) * 4;

        // Outer glow
        const glowRad = n.r + 14 + Math.sin(t * 2 + idx) * 4;
        const radGrad = ctx.createRadialGradient(nx, ny, n.r * 0.5, nx, ny, glowRad);
        radGrad.addColorStop(0, n.glow + '40');
        radGrad.addColorStop(1, 'transparent');
        ctx.fillStyle = radGrad;
        ctx.beginPath();
        ctx.arc(nx, ny, glowRad, 0, Math.PI * 2);
        ctx.fill();

        // Node circle
        ctx.fillStyle = '#0B1E15';
        ctx.strokeStyle = n.color;
        ctx.lineWidth = 2.5;
        ctx.beginPath();
        ctx.arc(nx, ny, n.r, 0, Math.PI * 2);
        ctx.fill();
        ctx.stroke();

        // Inner glowing core
        ctx.fillStyle = n.color;
        ctx.beginPath();
        ctx.arc(nx, ny, n.r * 0.4, 0, Math.PI * 2);
        ctx.fill();

        // Label
        ctx.font = '600 12px "Plus Jakarta Sans", sans-serif';
        ctx.fillStyle = '#E5E7EB';
        ctx.textAlign = 'center';
        ctx.fillText(n.label, nx, ny + n.r + 18);
      });

      animationFrameId = requestAnimationFrame(render);
    };

    render();

    return () => {
      window.removeEventListener('resize', handleResize);
      cancelAnimationFrame(animationFrameId);
    };
  }, []);

  return (
    <div className="relative w-full h-[450px] md:h-[540px] rounded-2xl overflow-hidden glass-card p-2">
      <div className="absolute top-4 left-4 z-10 flex items-center space-x-2 bg-rural-900/80 backdrop-blur-md px-3 py-1.5 rounded-full border border-emerald-500/20 text-xs text-emerald-300">
        <span className="w-2 h-2 rounded-full bg-emerald-400 animate-ping"></span>
        <span>Living Hyperlocal Ecosystem Stream</span>
      </div>
      <canvas ref={canvasRef} className="w-full h-full block" />
    </div>
  );
};
