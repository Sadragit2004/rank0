document.addEventListener("DOMContentLoaded", function() {
    const lazyVideos = [].slice.call(document.querySelectorAll("video.lazy-video"));

    if ("IntersectionObserver" in window) {
      let lazyVideoObserver = new IntersectionObserver(function(entries, observer) {
        entries.forEach(function(video) {
          if (video.isIntersecting) {
            let lazyVideo = video.target;
            lazyVideo.src = lazyVideo.dataset.src;
            lazyVideo.classList.remove("lazy-video");
            lazyVideoObserver.unobserve(lazyVideo);
          }
        });
      });

      lazyVideos.forEach(function(lazyVideo) {
        lazyVideoObserver.observe(lazyVideo);
      });
    }
  });

  document.addEventListener('DOMContentLoaded', function () {
    const isInExcludedArea = (element) => {
      const excludedSelectors = [
        'header', 'footer',
        '.header', '.footer',
        '.breadcrumb', '.breadcrumbs',
        'nav', '.navigation'
      ];
      return excludedSelectors.some(selector => element.closest(selector));
    };

    const hasDots = (text) => /(\.\.\.|---|ـ{2,}|\.{2,})/.test(text.trim());

    const applyLinkStyles = () => {
      const areas = ['main', 'article', 'section', '.content'];
      const allLinks = document.querySelectorAll('a:not([class])');

      allLinks.forEach(link => {
        link.style = '';
        const highlight = link.querySelector('.link-highlight');
        if (highlight) link.removeChild(highlight);

        const isInAllowedArea = areas.some(area => link.closest(area));
        const isInDiv = link.closest('div') && !isInExcludedArea(link);
        const linkText = link.textContent || link.innerText || '';
        const isTextWithDots = hasDots(linkText);

        if ((isInAllowedArea || isInDiv) && !isInExcludedArea(link) && isTextWithDots) {
          link.style.display = 'inline-block';
          link.style.padding = '12px 25px';
          link.style.background = 'linear-gradient(45deg, #ff6b6b, #4ecdc4, #45b7d1)';
          link.style.backgroundSize = '300% 300%';
          link.style.color = 'white';
          link.style.textDecoration = 'none';
          link.style.borderRadius = '25px';
          link.style.fontWeight = 'bold';
          link.style.boxShadow = '0 8px 20px rgba(0,0,0,0.3)';
          link.style.transition = 'all 0.4s ease';
          link.style.animation = 'gradientMove 3s ease infinite';
          link.style.textShadow = '0 2px 4px rgba(0,0,0,0.3)';
          link.style.border = '2px solid transparent';
          link.style.position = 'relative';
          link.style.overflow = 'hidden';

          const beforeElement = document.createElement('span');
          beforeElement.className = 'link-highlight';
          beforeElement.style.position = 'absolute';
          beforeElement.style.top = '0';
          beforeElement.style.left = '-100%';
          beforeElement.style.width = '100%';
          beforeElement.style.height = '100%';
          beforeElement.style.background = 'linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent)';
          beforeElement.style.transition = 'left 0.6s';
          link.appendChild(beforeElement);

          link.addEventListener('mouseenter', handleMouseEnter);
          link.addEventListener('mouseleave', handleMouseLeave);
          link.addEventListener('mousedown', handleMouseDown);
          link.addEventListener('mouseup', handleMouseUp);
        }
      });
    };

    const handleMouseEnter = function () {
      this.style.transform = 'translateY(-3px) scale(1.05)';
      this.style.boxShadow = '0 15px 30px rgba(0,0,0,0.4)';
      this.style.textShadow = '0 0 15px rgba(255,255,255,0.8)';
      this.querySelector('.link-highlight').style.left = '100%';
    };

    const handleMouseLeave = function () {
      this.style.transform = '';
      this.style.boxShadow = '0 8px 20px rgba(0,0,0,0.3)';
      this.style.textShadow = '0 2px 4px rgba(0,0,0,0.3)';
      this.querySelector('.link-highlight').style.left = '-100%';
    };

    const handleMouseDown = function () {
      this.style.transform = 'translateY(-1px) scale(1.02)';
    };

    const handleMouseUp = function () {
      this.style.transform = 'translateY(-3px) scale(1.05)';
    };

    const addKeyframes = () => {
      if (!document.getElementById('gradient-animation')) {
        const style = document.createElement('style');
        style.id = 'gradient-animation';
        style.textContent = `
          @keyframes gradientMove {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
          }
        `;
        document.head.appendChild(style);
      }
    };

    addKeyframes();
    applyLinkStyles();

    const observer = new MutationObserver(function (mutations) {
      let needsUpdate = false;
      mutations.forEach(function (mutation) {
        if (mutation.addedNodes.length) {
          needsUpdate = true;
        }
      });
      if (needsUpdate) applyLinkStyles();
    });

    observer.observe(document.body, {
      childList: true,
      subtree: true
    });
  });

  document.querySelectorAll('.service-entry *').forEach(el => {
    const tag = el.tagName.toLowerCase();
    const isHeading = ['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'a', 'table', 'li', 'ul', 'span', 'i'].includes(tag);
    const isEmpty = !el.textContent.trim();
    if (!isHeading && !isEmpty) {
      el.style.lineHeight = '3';
    }
  });
  
  
 