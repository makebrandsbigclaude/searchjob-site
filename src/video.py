# The intro video player: one self-contained snippet (CSS + HTML + JS) used on the home page and on how-it-works.
# Behaviour: poster shows first; when 55% of the phone is on screen it starts muted (allowed on every phone browser);
# tapping the video or the "Sound on" chip unmutes and restarts so the narration makes sense; leaving the screen pauses;
# captions are burned into the file so it reads muted. Native controls are the fallback if scripts fail.
import seo

VIDEO = '/assets/video/searchjob-intro.mp4'
POSTER = '/assets/video/intro-poster.jpg'

CSS = '''
.watch{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(28px,5vw,72px);align-items:center}
.phone{position:relative;width:min(100%,340px);margin:0 auto;aspect-ratio:9/16;border-radius:40px;background:#0C2620;padding:10px;box-shadow:0 30px 70px rgba(23,68,58,.28),0 2px 0 rgba(255,255,255,.4) inset}
.phone video{display:block;width:100%;height:100%;object-fit:cover;border-radius:32px;background:#17443A}
.phone .vbtn{position:absolute;left:50%;bottom:28px;transform:translateX(-50%);display:inline-flex;align-items:center;gap:8px;font:600 14px/1 "Instrument Sans",system-ui,sans-serif;color:#1C2321;background:#D98E32;border:0;border-radius:999px;padding:12px 18px;cursor:pointer;white-space:nowrap;box-shadow:0 8px 20px rgba(0,0,0,.25);transition:opacity .3s,transform .3s}
.phone .vbtn svg{width:16px;height:16px}
.phone.playing-sound .vbtn{opacity:0;pointer-events:none;transform:translate(-50%,8px)}
.phone .vplay{position:absolute;inset:10px;border-radius:32px;display:grid;place-items:center;background:rgba(12,38,32,.28);border:0;cursor:pointer;transition:opacity .3s}
.phone .vplay span{width:84px;height:84px;border-radius:50%;background:#FAF8F3;display:grid;place-items:center;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.phone .vplay svg{width:30px;height:30px;margin-left:5px}
.phone.started .vplay{opacity:0;pointer-events:none}
.phone .vbar{position:absolute;left:30px;right:30px;bottom:16px;height:3px;border-radius:2px;background:rgba(250,248,243,.25);overflow:hidden}
.phone .vbar i{display:block;height:100%;width:0;background:#D98E32}
.watch-copy h2{margin-bottom:14px}
.watch-copy ul{list-style:none;padding:0;margin:18px 0 26px;display:grid;gap:12px}
.watch-copy li{position:relative;padding-left:30px;line-height:1.5}
.watch-copy li::before{content:"";position:absolute;left:0;top:.55em;width:14px;height:14px;border-radius:50%;background:#D98E32}
.watch-copy .ig{display:inline-flex;align-items:center;gap:8px;margin-left:14px;font-weight:600;text-decoration:none;color:#17443A}
.watch-copy .ig svg{width:20px;height:20px}
@media (max-width:820px){.watch{grid-template-columns:1fr}.watch-copy{order:2}.phone{width:min(100%,320px)}.watch-copy .ig{margin:12px 0 0;display:inline-flex}}
'''

IG_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'

def player(idx='v1'):
    return f'''<div class="phone" id="{idx}">
  <video playsinline preload="none" muted poster="{POSTER}" aria-label="SearchJob in 30 seconds: how the job-search agent works">
    <source src="{VIDEO}" type="video/mp4">
    Your browser cannot play this video. <a href="{VIDEO}">Download it</a> or <a href="{seo.INSTAGRAM}">watch on Instagram</a>.
  </video>
  <button class="vplay" type="button" aria-label="Play the video"><span><svg viewBox="0 0 24 24" fill="#17443A"><path d="M6 4l14 8-14 8z"/></svg></span></button>
  <button class="vbtn" type="button"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5L6 9H2v6h4l5 4z"/><path d="M15.5 8.5a5 5 0 010 7"/><path d="M18.5 5.5a9 9 0 010 13"/></svg>Sound on</button>
  <div class="vbar" aria-hidden="true"><i></i></div>
</div>'''

def section(heading, intro, bullets, cta_href='/apply.html', cta_text='Tell us about your search', idx='v1', cls='', wrap_cls='wrap'):
    lis = ''.join(f'<li>{b}</li>' for b in bullets)
    return f'''<section id="watch" class="{cls}"><div class="{wrap_cls} watch">
  {player(idx)}
  <div class="watch-copy">
    <h2>{heading}</h2>
    <p>{intro}</p>
    <ul>{lis}</ul>
    <div><a class="btn" href="{cta_href}">{cta_text}</a><a class="ig" href="{seo.INSTAGRAM}" rel="noopener" target="_blank">{IG_SVG}@searchjob.io</a></div>
  </div>
</div></section>'''

JS = r'''
(function(){
  var phones=document.querySelectorAll('.phone');if(!phones.length)return;
  phones.forEach(function(ph){
    var v=ph.querySelector('video'),play=ph.querySelector('.vplay'),snd=ph.querySelector('.vbtn'),bar=ph.querySelector('.vbar i');
    var userStarted=false;
    function start(withSound){
      if(withSound){v.muted=false;v.currentTime=0;ph.classList.add('playing-sound');userStarted=true;}
      var p=v.play();if(p&&p.catch)p.catch(function(){ if(withSound){ v.muted=true; ph.classList.remove('playing-sound'); userStarted=false; var q=v.play(); if(q&&q.catch) q.catch(function(){ ph.classList.remove('started'); }); } else { ph.classList.remove('started'); } });
      ph.classList.add('started');
    }
    play.addEventListener('click',function(){start(true);});
    snd.addEventListener('click',function(){start(true);});
    v.addEventListener('click',function(){ if(v.muted){start(true);} else if(v.paused){v.play();} else {v.pause();} });
    v.addEventListener('timeupdate',function(){ if(v.duration) bar.style.width=(v.currentTime/v.duration*100)+'%'; });
    v.addEventListener('ended',function(){ ph.classList.remove('started','playing-sound'); v.muted=true; v.currentTime=0; v.load(); });
    v.addEventListener('error',function(){ v.controls=true; });
    if('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches){
      new IntersectionObserver(function(es){es.forEach(function(e){
        if(e.intersectionRatio>=0.55){ if(v.paused && !v.ended && !userStarted){ v.muted=true; start(false); } }
        else if(e.intersectionRatio<0.2 && !v.paused){ v.pause(); }
      });},{threshold:[0,0.2,0.55,1]}).observe(ph);
    }
  });
})();
'''

def video_ld(page):
    return seo.video_ld('SearchJob in 30 seconds: how the job-search agent works',
                        'An agent that finds roles near you and remote anywhere, rewrites your CV for each posting with its ATS keywords, applies in your name every night and follows up. You touch it once: when a recruiter replies.',
                        VIDEO, POSTER, 'PT33S', '2026-12-30', page)
