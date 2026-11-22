#!/usr/bin/env python3
"""Create verified HEVC web copies from an explicit inventory; never alter originals."""
import argparse, json, subprocess, time
from pathlib import Path

def probe(path):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(path)]))
def packets(path):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts_time,duration_time','-of','json',str(path)]))['packets']

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inventory',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--encoder',choices=['hevc_videotoolbox','libx265'],default='hevc_videotoolbox')
    args=parser.parse_args(); args.output.mkdir(parents=True,exist_ok=True)
    records=json.loads(args.inventory.read_text()); results=[]
    report=args.output/'compression-report.json'
    previous={r['slug']:r for r in json.loads(report.read_text())} if report.exists() else {}
    for index,item in enumerate(records,1):
        source=Path(item['absolute_path']); target=args.output/(item['slug']+'.mp4')
        fingerprint={'size':source.stat().st_size,'mtime_ns':source.stat().st_mtime_ns}
        old=previous.get(item['slug'])
        if old and old.get('source_fingerprint')==fingerprint and target.exists() and target.stat().st_size==old['output_bytes']:
            results.append(old); print(f'[{index}/{len(records)}] Already verified: {target.name}',flush=True);continue
        if target.exists(): raise RuntimeError(f'Refusing to overwrite existing unverified output: {target}')
        info=probe(source); duration=float(info['format']['duration']); video=next(s for s in info['streams'] if s['codec_type']=='video'); audios=[s for s in info['streams'] if s['codec_type']=='audio']
        audio_rate=min(128000,int(audios[0].get('bit_rate') or 128000)) if audios else 0
        audio_rate=max(32000,audio_rate) if audios else 0
        # About half the source size, with an 80 MB target and 90 MB hard ceiling.
        # Preserve a modest bitrate floor for already highly compressed sources.
        source_rate=int(video.get('bit_rate') or source.stat().st_size*8/duration)
        video_rate=min(max(source_rate*.55,min(source_rate*.9,500000)),80000000*8*.94/duration-audio_rate)
        if args.encoder == 'libx265': video_rate=80000000*8*.94/duration-audio_rate
        video_rate=max(50000,int(video_rate)); started=time.time()
        print(f'[{index}/{len(records)}] Encoding {target.name}: {duration:.1f}s, {video["width"]}×{video["height"]}, {video_rate//1000} kb/s',flush=True)
        temp=target.with_suffix('.partial.mp4'); log=target.with_suffix('.encode.log')
        for attempt in range(4):
            command=['ffmpeg','-hide_banner','-loglevel','warning','-y','-i',str(source),'-map','0:v:0']
            if audios:command+=['-map','0:a:0','-c:a','aac','-b:a',str(audio_rate)]
            command+=['-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2','-c:v',args.encoder]
            if args.encoder == 'libx265': command+=['-preset','fast','-crf','21','-maxrate',str(video_rate),'-bufsize',str(video_rate*2),'-x265-params','pools=4:frame-threads=2:log-level=error']
            else: command+=['-b:v',str(video_rate)]
            command+=['-fps_mode','passthrough','-enc_time_base','demux','-tag:v','hvc1','-pix_fmt','yuv420p','-movflags','+faststart',str(temp)]
            with log.open('w') as handle:subprocess.run(command,stdout=handle,stderr=handle,check=True)
            if temp.stat().st_size < 90000000:break
            video_rate=int(video_rate*(80000000/temp.stat().st_size)*.9)
            print(f'  Retrying at {video_rate//1000} kb/s to satisfy file-size ceiling',flush=True)
        if temp.stat().st_size>=90000000:raise RuntimeError(f'Size target not met: {temp}')
        source_packets=sorted(packets(source),key=lambda p:float(p['pts_time']))
        output_packets=packets(temp)
        sorted_output=sorted(output_packets,key=lambda p:float(p['pts_time']))
        assert len(source_packets)==len(sorted_output), 'Frame count changed'
        assert all(abs(float(a['pts_time'])-float(b['pts_time']))<.002 for a,b in zip(source_packets,sorted_output)), 'Frame timing changed'
        # VideoToolbox guesses the final frame hold for old variable-rate footage.
        # Restore that packet duration by remuxing, without another lossy encode.
        tail=source_packets[-1]; out_tail=sorted_output[-1]
        if abs(float(tail.get('duration_time',0))-float(out_tail.get('duration_time',0)))>.005:
            last_index=output_packets.index(out_tail)
            hold=float(tail['duration_time'])
            fixed=temp.with_name(temp.stem+'.timing.mp4')
            subprocess.run(['ffmpeg','-v','error','-y','-i',str(temp),'-map','0','-c','copy','-bsf:v',f"setts=duration='if(eq(N,{last_index}),{hold}/TB,DURATION)'",'-movflags','+faststart',str(fixed)],check=True)
            fixed.replace(temp)
        output=probe(temp); outvideo=next(s for s in output['streams'] if s['codec_type']=='video')
        assert outvideo['codec_name']=='hevc' and outvideo.get('codec_tag_string')=='hvc1'
        assert (outvideo['width'],outvideo['height'])==((video['width']+1)//2*2,(video['height']+1)//2*2)
        if video.get('nb_frames'): assert int(outvideo['nb_frames']) == int(video['nb_frames']), 'Frame count changed'
        # r_frame_rate is an estimate for variable-rate files, not a playback contract.
        assert sum(s['codec_type']=='audio' for s in output['streams'])==bool(audios)
        assert abs(float(output['format']['duration'])-duration)<.5
        # Decode every frame, detecting truncation and damaged output before publishing.
        subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(temp),'-map','0:v:0','-map','0:a:0?','-f','null','-'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
        temp.rename(target)
        result={'slug':item['slug'],'encoder':args.encoder,'title':item['title'],'source':str(source),'source_fingerprint':fingerprint,'output':str(target.resolve()),'original_bytes':source.stat().st_size,'output_bytes':target.stat().st_size,'duration_seconds':duration,'width':outvideo['width'],'height':outvideo['height'],'padded_pixels':{'right':outvideo['width']-video['width'],'bottom':outvideo['height']-video['height']},'source_fps':video['avg_frame_rate'],'output_fps':outvideo['avg_frame_rate'],'source_frames':video.get('nb_frames'),'output_frames':outvideo.get('nb_frames'),'audio_preserved':bool(audios),'full_decode_verified':True,'frame_timing_verified':True,'seconds_to_encode_and_verify':round(time.time()-started,1)}
        results.append(result);report.write_text(json.dumps(results,indent=2))
        print(f'  Verified {result["output_bytes"]/1e6:.1f} MB ({result["seconds_to_encode_and_verify"]}s)',flush=True)
    report.write_text(json.dumps(results,indent=2))
    print(f'COMPLETE: {len(results)} videos, {sum(r["output_bytes"] for r in results)/1e6:.1f} MB total.',flush=True)
if __name__=='__main__':main()
