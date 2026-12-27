# join.py : pond frames (this PC) + collider clip + text and Uncle Yons + sound -> out/2026-12-27_rasengan.mp4
import os, subprocess, imageio_ffmpeg
D = os.path.dirname(os.path.abspath(__file__)); J = os.path.join(D, 'join'); F = os.path.join(D, 'frames_v3', 's%04d.jpg'); O = os.path.join(D, 'out_v3', '2026-12-27_rasengan.mp4')
fc = ('[0:v]format=gbrp,setsar=1,fps=60[a];[1:v]format=gbrp,setsar=1[b];[2:v]format=gbrp,setsar=1[c];[a][b][c]concat=n=3:v=1:a=0[bg];'
      '[3:v]format=gbrp[t];[4:v]scale=in_range=tv:out_range=pc,format=gray,split[al][a2];[a2]format=gbrp[a3];[t][a3]unpremultiply=planes=7[u];[u][al]alphamerge,format=gbrap[ov];[bg][ov]overlay=0:0:format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]')
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', '-framerate', '60', '-start_number', '0', '-t', '21.45', '-i', F, '-i', os.path.join(J, 'kol.mp4'), '-framerate', '60', '-start_number', '1835', '-i', F,
  '-i', os.path.join(J, 'text.mp4'), '-i', os.path.join(J, 'alpha.mp4'), '-i', os.path.join(J, 'sound.flac'), '-filter_complex', fc, '-map', '[v]', '-map', '5:a', '-r', '60', '-force_key_frames', 'expr:gte(t,n_forced*2.5)', '-frames:v', '2389', '-c:v', 'libx264', '-crf', '18', '-maxrate', '8M', '-bufsize', '16M', '-preset', 'slow', '-tune', 'film',
  '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', O], check=True)
print('DONE', O, os.path.getsize(O))
# small pieces (each under 4 MB, no quality change) + clean stills for the thumbnails, to bring the result back to the project
P = os.path.join(D, 'out_v3', 'parts'); os.makedirs(P, exist_ok=True); import shutil
subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', '-i', O, '-map', '0:v', '-c', 'copy', '-f', 'segment', '-segment_time', '2.4', '-reset_timestamps', '1', os.path.join(P, 'p%02d.mp4')], check=True)
for f in (590, 700, 740, 1040, 1968, 2040): shutil.copy(F % f, os.path.join(P, f's{f:04d}.jpg'))
for x in sorted(os.listdir(P)): print(x, os.path.getsize(os.path.join(P, x)))
