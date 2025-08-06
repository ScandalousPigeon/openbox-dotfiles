document.addEventListener('DOMContentLoaded', function () {
    const items = document.querySelectorAll('.carousel-item');
    const prevBtn = document.querySelector('.carousel-btn.prev');
    const nextBtn = document.querySelector('.carousel-btn.next');
    let currentIndex = 0;
  
    function showItem(index) {
      items.forEach((item, i) => {
        item.classList.toggle('active', i === index);
      });
    }
  
    prevBtn.addEventListener('click', function () {
      currentIndex = (currentIndex === 0) ? items.length - 1 : currentIndex - 1;
      showItem(currentIndex);
    });
  
    nextBtn.addEventListener('click', function () {
      currentIndex = (currentIndex + 1) % items.length;
      showItem(currentIndex);
    });
  
    // Optional: Auto-slide every 5 seconds
    setInterval(() => {
      currentIndex = (currentIndex + 1) % items.length;
      showItem(currentIndex);
    }, 5000);
  });
  