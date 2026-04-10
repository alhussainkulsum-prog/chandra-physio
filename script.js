if(document.querySelector('.mySwiper')) {
    const swiper = new Swiper('.mySwiper', {
        effect: 'coverflow',
        grabCursor: true,
        centeredSlides: true,
        slidesPerView: 'auto',
        coverflowEffect: {
            rotate: 15, 
            stretch: 0,
            depth: 400,   
            modifier: 1, 
            slideShadows: true,
        },
        navigation: {
            nextEl: '.swiper-button-next',
            prevEl: '.swiper-button-prev',
        },
        pagination: {
            el: '.swiper-pagination',
            clickable: true,
        },
        loop: true,
        autoplay: {
            delay: 4500,
            disableOnInteraction: false,
        }
    });
}

VanillaTilt.init(document.querySelectorAll("[data-tilt]"), {
    max: 8,
    speed: 400,
    glare: true,
    "max-glare": 0.2,
    perspective: 1000
});

// Intersection Observer for 3D Entrance on Scroll
document.addEventListener('DOMContentLoaded', () => {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: "0px 0px -50px 0px"
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.animation = 'none';
                entry.target.offsetHeight; /* trigger reflow */
                entry.target.style.animation = null; 
                entry.target.style.opacity = '1';
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    document.querySelectorAll('.fade-up').forEach(el => {
        el.style.opacity = '0';
        observer.observe(el);
    });
});
