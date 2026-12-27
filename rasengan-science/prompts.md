# Twelve prompts: a Rasengan that looks real

For WHAT IF! Sains di Balik Anime. Paste them into Claude Code one at a time, in this order. `source` holds the code of the finished page.
The method (a flat scene, then twelve named techniques, each behind a switch) follows the "Rally: twelve prompts" package. The scene, the character and the code are our own.

## 0. First

You are working on rasengan-science/index.html, an interactive 3D scientific animation of the physics behind the Rasengan in three.js 0.185 that runs from one file. I will give you twelve prompts, one at a time. Rules for all of them:
- Add only what the prompt asks for. Keep the core energy sphere, chakra flow lines, hand emitter and camera as they are, unless a prompt says otherwise.
- Put every step behind a switch: one new line in the WORDS list with a name, on: true, and a set(on) function that really turns it on and off while the animation runs. It blends in over about a second, it never pops.
- Keep earlier steps working. If two steps need passes after the 3D picture, use one EffectComposer for all of them.
- When you are done, open the page in a browser, look for errors in the console, run the simulation for ten seconds, take a picture with the switch off and one with it on, and compare them. If I would not see the difference in one second, make it stronger.
- Score the picture with Frame_notmad42 (thumbnail, light, colors, shadows, depth). Fix every check below 4.
- The folder source has the code of the finished animation.

## 1. Procedural noise
*bola polos jadi pusaran*

Add procedural noise with a small value noise and an fbm of 4 octaves, no textures. Inside the ball, twist the noise around the spin axis, faster at the waist than at the poles, so it looks like a fluid. Raise the banks and turn the smooth stones into rock. The toy trees shrink away and a bamboo grove grows in their place. Keep a flat and a noisy set of points for every shape, so the switch can move between them.

## 2. Normal maps
*batu, kulit, dan kain bertekstur*

Add normal maps made in code: stone, woven cotton, skin and water ripples. Build a height picture first, make the normals from its slopes, and wrap at the edges so no seam shows. Read them by world position from three sides.

## 3. Roughness map
*batu basah mengilap, kain tidak*

Give every surface its own shine. Stone near the water is wet, dark and shiny, stone above it is dry. Eyes and the gold clip shine, the T-shirt does not. Water reflects the sky. Make a simple environment with PMREMGenerator so there is something to reflect.

## 4. Ambient occlusion
*bayangan di sela jari*

Write a pass that uses the depth texture and darkens gaps: between the fingers, in the folds of the clothes, under the hair, between stones, where the body meets the water. Two sizes, 3 cm and 15 cm. The ball makes its own light, so it never gets dark.

## 5. HDRI sky
*senja datang*

Replace the flat sky with a sunset HDRI from Poly Haven (CC0), built into the file. Use it as background and as environment. Turn off the white daylight. The sun stands behind the hero, above the picture, and the ball becomes the main light on the face. Far bamboo fades into haze.

## 6. Soft shadows
*bayangan bambu jatuh ke kolam*

Turn on soft shadows for the sun. Bamboo throws long stripes over the pond and the bank. Leave a lane open so a rim of sun still reaches the hair and shoulder. Blend with light.shadow.intensity.

## 7. Planar reflection
*kolam jadi cermin*

Turn the pond into a mirror: draw the scene a second time from under the water with an oblique near plane. Mix by angle, break it with ripples that run out from below the ball.

## 8. Subsurface scattering
*cahaya menembus jari*

Let the light of the ball go through thin things. Fingers glow warm, the cloth near the ball glows a little blue, leaves in front of the sun light up.

## 9. Particles
*chakra tersedot dan dipadatkan*

Add particles where each one is a formula of time, nothing grows. Three kinds: grains that spiral in and are pressed onto the ball, brighter the closer they get; drops pulled out of the pond; sparks thrown off the waist of the ball. Keep them off the face.

## 10. Volumetric light
*cahaya menembus kabut*

Walk from the camera to every point in 30 steps and collect light from thin, uneven mist. Half of the steps sit around the ball. The sun only counts where its shadow map says it is not blocked, so shafts stand between the bamboo. Work at half size and blur.

## 11. Motion blur
*putarannya terasa*

Turn every point of the ball back around its axis and average 16 samples along that way. Smear the air right around the ball too. The hero stays sharp. For the rest use the camera of the last picture.

## 12. Color grade
*jadi seperti film*

As the very last step: a film curve, a soft glow around bright points only, cold shadows and warm lights, darker corners, a tiny color shift at the edges, fine grain. If I notice one of them on its own, it is too strong. Then compare it with the flat scene you started from.
