set -e
export XDG_CACHE_HOME=$PWD/medien/blend BLENDER_USER_CONFIG=$PWD/medien/blend BLENDER_USER_EXTENSIONS=$PWD/medien/blend/ext
for n in 1 2;do
 blender -b -t 2 -noaudio -P medien/lager.py -- $n > medien/render$n.log 2>&1
 ffmpeg -loglevel error -y -framerate 15/2 -pattern_type glob -i "medien/shot$n/*.png" -filter:v "tpad=stop_mode=clone:stop_duration=0.6,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:search_param=12,format=yuv420p" -t 10 -c:v libx264 -preset fast -crf 19 -movflags +faststart medien/Lager$n.mp4
done
