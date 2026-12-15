---
layout: page
title: Friend or Enemy
permalink: /test/projects/friend-or-enemy/
---

<div class="test-banner" role="status">
  <span class="test-banner-icon">🧪</span>
  <div>
    <strong>TESTVERSIE · PORTFOLIO IN ONTWIKKELING</strong>
    <p>This is a preview of the portfolio. Project information, images and videos are still being completed.</p>
  </div>
</div>

# Friend or Enemy

**360° Video · Safety Awareness · Life Coaching**

Friend or Enemy is an educational application designed to support girls who have been exposed to sexual violence. Through immersive 360-degree video scenarios, the experience explores situations that can occur in everyday life and offers clues about recognising risk and considering ways to get to safety.

The aim is to create a space to recognise potentially unsafe situations, think through possible responses and understand that it is possible to seek help and report abuse.

## Explore situations in 360°

The application uses 360-degree videos to place the viewer inside scenarios based on frequently occurring situations.

The scenarios provide cues and ideas about how someone might respond or leave a situation that feels unsafe. The immersive format is intended to make the situations more recognisable and encourage reflection on possible choices.

## Understanding sextortion and reporting

One of the scenarios focuses on sextortion. It shows a situation in which the victim reports what is happening and the story depicts the perpetrator being arrested by the police.

This scenario is intended to reinforce that reporting sextortion is an option and that seeking help can lead to action. The depicted arrest is part of the scenario; real-world outcomes depend on the circumstances and the authorities involved.

## Developed in cooperation with Captain VR8 Life Coaching

The application was developed in cooperation with **Captain VR8 Life Coaching**, combining immersive 360-degree storytelling with a life-coaching perspective.

## Video

<div class="video-embed foe-360-wrap" id="friend-or-enemy-360">
  <iframe
    id="friend-or-enemy-360-iframe"
    src="https://www.youtube-nocookie.com/embed/w0etKFRB9sg?enablejsapi=1&amp;origin=https%3A%2F%2Fjoostbos.github.io&amp;playsinline=1"
    title="Friend or Enemy – 360-degree video"
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
    referrerpolicy="strict-origin-when-cross-origin"
    allowfullscreen>
  </iframe>
  <div
    class="foe-360-drag-layer"
    id="friend-or-enemy-360-drag-layer"
    tabindex="0"
    aria-label="Drag to look around inside the Friend or Enemy 360-degree video. Click to play or pause.">
  </div>
</div>

<p id="friend-or-enemy-360-help" class="foe-360-help">
  Start or pause with a click, then drag inside the video to look around in 360°. The YouTube controls at the bottom remain available.
</p>

<style>
  .foe-360-wrap { isolation: isolate; }
  .foe-360-wrap .foe-360-drag-layer {
    position: absolute;
    inset: 0 0 52px;
    z-index: 3;
    pointer-events: none;
    cursor: grab;
    touch-action: none;
    background: transparent;
    outline: none;
  }
  .foe-360-wrap .foe-360-drag-layer:active { cursor: grabbing; }
  .foe-360-wrap .foe-360-drag-layer:focus-visible {
    outline: 3px solid #7357d9;
    outline-offset: -4px;
  }
  .foe-360-help { margin-top: -0.5rem; font-size: .95rem; }
</style>

<script>
(function () {
  var iframe = document.getElementById('friend-or-enemy-360-iframe');
  var dragLayer = document.getElementById('friend-or-enemy-360-drag-layer');
  var help = document.getElementById('friend-or-enemy-360-help');
  if (!iframe || !dragLayer || !help) return;

  var player = null;
  var activePointer = null;
  var startX = 0;
  var startY = 0;
  var startYaw = 0;
  var startPitch = 0;
  var startRoll = 0;
  var startFov = 100;
  var dragged = false;
  var touchDrag = false;
  var pendingYaw = 0;
  var pendingPitch = 0;
  var animationFrame = 0;
  var dragSensitivity = 0.18;

  function sphericalProperties() {
    if (!player || typeof player.getSphericalProperties !== 'function') return null;
    try {
      var values = player.getSphericalProperties();
      if (!values || typeof values.yaw !== 'number' || typeof values.pitch !== 'number') return null;
      return values;
    } catch (error) {
      return null;
    }
  }

  function enableDragWhenReady() {
    var values = sphericalProperties();
    if (!values) return false;

    startYaw = values.yaw;
    startPitch = values.pitch;
    startRoll = typeof values.roll === 'number' ? values.roll : 0;
    startFov = typeof values.fov === 'number' ? values.fov : 100;
    dragLayer.style.pointerEvents = 'auto';
    help.textContent = 'Drag inside the video to look around in 360°. Click without dragging to play or pause. The YouTube controls at the bottom remain available.';
    return true;
  }

  function updateView() {
    animationFrame = 0;
    if (!player || typeof player.setSphericalProperties !== 'function') return;
    var settings = {
      yaw: pendingYaw,
      pitch: pendingPitch,
      roll: startRoll,
      fov: startFov
    };
    if (touchDrag) settings.enableOrientationSensor = false;
    try {
      player.setSphericalProperties(settings);
    } catch (error) {
      help.textContent = '360° drag control is unavailable in this browser. You can still open the video on YouTube.';
    }
  }

  dragLayer.addEventListener('pointerdown', function (event) {
    var values = sphericalProperties();
    if (!values) return;

    activePointer = event.pointerId;
    dragged = false;
    touchDrag = event.pointerType === 'touch';
    startX = event.clientX;
    startY = event.clientY;
    startYaw = values.yaw;
    startPitch = values.pitch;
    startRoll = typeof values.roll === 'number' ? values.roll : 0;
    startFov = typeof values.fov === 'number' ? values.fov : 100;
    pendingYaw = startYaw;
    pendingPitch = startPitch;

    if (touchDrag) {
      try {
        player.setSphericalProperties({
          yaw: startYaw,
          pitch: startPitch,
          roll: startRoll,
          fov: startFov,
          enableOrientationSensor: false
        });
      } catch (error) {}
    }

    try { dragLayer.setPointerCapture(event.pointerId); } catch (error) {}
    event.preventDefault();
  });

  dragLayer.addEventListener('pointermove', function (event) {
    if (activePointer !== event.pointerId) return;

    var deltaX = event.clientX - startX;
    var deltaY = event.clientY - startY;
    if (!dragged && Math.hypot(deltaX, deltaY) < 4) return;

    dragged = true;
    pendingYaw = ((startYaw + deltaX * dragSensitivity) % 360 + 360) % 360;
    pendingPitch = Math.max(-90, Math.min(90, startPitch - deltaY * dragSensitivity));

    if (!animationFrame) animationFrame = requestAnimationFrame(updateView);
    event.preventDefault();
  });

  function finishPointer(event) {
    if (activePointer !== event.pointerId) return;
    var wasDragged = dragged;
    activePointer = null;

    try {
      if (dragLayer.hasPointerCapture(event.pointerId)) {
        dragLayer.releasePointerCapture(event.pointerId);
      }
    } catch (error) {}

    if (!wasDragged && player) {
      try {
        if (player.getPlayerState() === 1) player.pauseVideo();
        else player.playVideo();
      } catch (error) {}
    }
  }

  dragLayer.addEventListener('pointerup', finishPointer);
  dragLayer.addEventListener('pointercancel', function (event) {
    if (activePointer === event.pointerId) activePointer = null;
  });

  dragLayer.addEventListener('keydown', function (event) {
    var values = sphericalProperties();
    if (!values) return;
    var yaw = values.yaw;
    var pitch = values.pitch;
    var step = event.shiftKey ? 12 : 4;

    if (event.key === 'ArrowLeft') yaw = (yaw - step + 360) % 360;
    else if (event.key === 'ArrowRight') yaw = (yaw + step) % 360;
    else if (event.key === 'ArrowUp') pitch = Math.min(90, pitch + step);
    else if (event.key === 'ArrowDown') pitch = Math.max(-90, pitch - step);
    else if (event.key === ' ' || event.key === 'Enter') {
      event.preventDefault();
      if (player.getPlayerState() === 1) player.pauseVideo();
      else player.playVideo();
      return;
    } else return;

    event.preventDefault();
    try {
      player.setSphericalProperties({
        yaw: yaw,
        pitch: pitch,
        roll: typeof values.roll === 'number' ? values.roll : 0,
        fov: typeof values.fov === 'number' ? values.fov : 100
      });
    } catch (error) {}
  });

  function createPlayer() {
    if (player || !window.YT || !window.YT.Player) return;
    player = new window.YT.Player(iframe, {
      events: {
        onReady: function () {
          var attempts = 0;
          var probe = window.setInterval(function () {
            attempts += 1;
            if (enableDragWhenReady()) {
              window.clearInterval(probe);
            } else if (attempts >= 80) {
              window.clearInterval(probe);
              help.textContent = 'The embedded player did not expose its 360° view controls. Open the video on YouTube to use its full 360° viewer.';
            }
          }, 250);
        },
        onStateChange: function () {
          enableDragWhenReady();
        }
      }
    });
  }

  if (window.YT && window.YT.Player) {
    createPlayer();
  } else {
    var previousReady = window.onYouTubeIframeAPIReady;
    window.onYouTubeIframeAPIReady = function () {
      if (typeof previousReady === 'function') previousReady();
      createPlayer();
    };

    if (!document.querySelector('script[src="https://www.youtube.com/iframe_api"]')) {
      var apiScript = document.createElement('script');
      apiScript.src = 'https://www.youtube.com/iframe_api';
      apiScript.async = true;
      document.head.appendChild(apiScript);
    }
  }
})();
</script>

<p><a href="https://www.youtube.com/watch?v=w0etKFRB9sg" target="_blank" rel="noopener">Watch the Friend or Enemy video on YouTube</a></p>

## Screenshots

The screenshots below show three scenarios from the application. Click an image to open it at full size.

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:1rem;align-items:start;">
  <figure style="margin:0;">
    <a href="{{ '/assets/images/friend-or-enemy/catcalling.webp' | relative_url }}">
      <img src="{{ '/assets/images/friend-or-enemy/catcalling.webp' | relative_url }}" alt="Catcalling scenario from Friend or Enemy" loading="lazy" decoding="async" style="display:block;width:100%;height:auto;border-radius:8px;">
    </a>
    <figcaption style="margin-top:0.5rem;text-align:center;font-weight:600;">Catcalling</figcaption>
  </figure>
  <figure style="margin:0;">
    <a href="{{ '/assets/images/friend-or-enemy/netflix.webp' | relative_url }}">
      <img src="{{ '/assets/images/friend-or-enemy/netflix.webp' | relative_url }}" alt="Netflix scenario from Friend or Enemy" loading="lazy" decoding="async" style="display:block;width:100%;height:auto;border-radius:8px;">
    </a>
    <figcaption style="margin-top:0.5rem;text-align:center;font-weight:600;">Netflix</figcaption>
  </figure>
  <figure style="margin:0;">
    <a href="{{ '/assets/images/friend-or-enemy/sextortion.webp' | relative_url }}">
      <img src="{{ '/assets/images/friend-or-enemy/sextortion.webp' | relative_url }}" alt="Sextortion scenario from Friend or Enemy" loading="lazy" decoding="async" style="display:block;width:100%;height:auto;border-radius:8px;">
    </a>
    <figcaption style="margin-top:0.5rem;text-align:center;font-weight:600;">Sextortion</figcaption>
  </figure>
</div>

## Project details

- **Purpose:** Awareness and education around sexual violence and sextortion
- **Audience:** Girls who have been exposed to sexual violence
- **Format:** Immersive 360-degree video scenarios
- **Topics:** Recognising unsafe situations, considering ways to get to safety, and reporting sextortion
- **Development partner:** Captain VR8 Life Coaching

---

[← Back to all test projects]({{ '/test/projects/' | relative_url }})
