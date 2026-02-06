document.querySelectorAll('.memory').forEach(el => {
    el.addEventListener('mouseover', () => {
        el.style.opacity = 1;
        el.style.filter = 'blur(0px)';
    });
    el.addEventListener('mouseout', () => {
        // fade back according to strength
        let strength = parseFloat(el.style.opacity);
        let blur = (1 - strength) * 5;
        el.style.filter = `blur(${blur}px)`;
        el.style.opacity = strength;
    });
});
