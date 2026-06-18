import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Time Picker", page_icon="🕐", layout="centered")

st.markdown("""
<style>
    #MainMenu{visibility:hidden}footer{visibility:hidden}header{visibility:hidden}
    .stApp{background:#f0f0f0}
</style>
""", unsafe_allow_html=True)

st.markdown(
    "<h2 style='text-align:center;color:#311b92;font-weight:500;margin-bottom:4px;'>🕐 Time Picker</h2>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align:center;color:#888;font-size:14px;margin-bottom:0.5rem;'>Select or enter a time</p>",
    unsafe_allow_html=True
)

PICKER_HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8"/>
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif}
body{background:transparent;display:flex;justify-content:center;padding:8px 0 16px 0}
.wrap{width:100%;max-width:640px;display:flex;flex-direction:column;align-items:center;gap:16px}
.row{display:flex;gap:20px;justify-content:center;flex-wrap:wrap;width:100%}
.card{background:#fff;border-radius:16px;padding:20px;flex:1;min-width:260px;max-width:295px;
      box-shadow:0 2px 10px rgba(0,0,0,0.09)}
.card-lbl{font-size:10px;color:#888;letter-spacing:.12em;text-transform:uppercase;
          margin-bottom:14px;font-weight:600}
.trow{display:flex;align-items:center;gap:5px;margin-bottom:18px}
.seg{width:80px;height:64px;border-radius:10px;display:flex;align-items:center;
     justify-content:center;font-size:46px;font-weight:400;cursor:pointer}
.seg.on{background:#ede7f6;color:#4527a0}
.seg.off{background:#f0f0f0;color:#1a1a1a}
.colon{font-size:42px;color:#1a1a1a;font-weight:300}
.ampm{display:flex;flex-direction:column;border:1.5px solid #9e9e9e;
      border-radius:8px;overflow:hidden;margin-left:4px}
.ampm button{width:50px;height:31px;border:none;font-size:13px;font-weight:600;
             cursor:pointer;background:#fff;color:#555}
.ampm button.on{background:#ede7f6;color:#4527a0}
.ampm-div{height:1.5px;background:#9e9e9e}
.clock-wrap{display:flex;justify-content:center;margin-bottom:14px}
.brow{display:flex;align-items:center;justify-content:flex-end}
.btns{display:flex;gap:8px}
.cancel-btn{background:#fff;border:1.5px solid #ddd;border-radius:8px;
            padding:8px 18px;font-size:13px;font-weight:500;color:#555;cursor:pointer}
.cancel-btn:hover{background:#f5f5f5}
.ok-btn{background:#6750A4;border:none;border-radius:8px;
        padding:8px 22px;font-size:13px;font-weight:600;color:#fff;cursor:pointer}
.ok-btn:hover{background:#4527a0}
.kb-field{margin-bottom:14px}
.kb-field label{font-size:12px;color:#888;display:block;margin-bottom:6px;font-weight:500}
.kb-inp-row{display:flex;align-items:center;border:1.5px solid #ddd;border-radius:8px;overflow:hidden}
.kb-inp{flex:1;border:none;outline:none;font-size:32px;font-weight:400;
        text-align:center;padding:10px 6px;background:#fff;color:#1a1a1a;
        -moz-appearance:textfield;width:0}
.kb-inp::-webkit-outer-spin-button,.kb-inp::-webkit-inner-spin-button{-webkit-appearance:none}
.kb-spin{display:flex;flex-direction:column;border-left:1.5px solid #ddd}
.kb-spin button{width:36px;height:30px;border:none;background:#fafafa;cursor:pointer;
                font-size:18px;color:#555;display:flex;align-items:center;justify-content:center}
.kb-spin button:hover{background:#ede7f6}
.kb-spin-div{height:1.5px;background:#ddd}
.period-lbl{font-size:12px;color:#888;font-weight:500;margin-bottom:6px}
.period-row{display:flex;gap:8px;margin-bottom:16px}
.period-btn{flex:1;padding:8px;border-radius:8px;border:1.5px solid #ddd;
            font-size:13px;font-weight:600;cursor:pointer;background:#fff;color:#555}
.period-btn.on{background:#ede7f6;color:#4527a0;border-color:#b39ddb}
.result{background:#ede7f6;border-radius:12px;padding:14px 20px;
        text-align:center;display:none;width:100%;max-width:640px}
.res-time{font-size:32px;font-weight:500;color:#311b92}
.res-sub{font-size:13px;color:#7e57c2;margin-top:4px}
.res-ok{color:#2e7d32;font-size:13px;font-weight:600;margin-top:6px}
</style>
</head>
<body>
<div class="wrap">
<div class="row">

  <div class="card">
    <div class="card-lbl">Select time</div>
    <div class="trow">
      <div class="seg on"  id="dh" onclick="setActive('h')">7</div>
      <div class="colon">:</div>
      <div class="seg off" id="dm" onclick="setActive('m')">00</div>
      <div class="ampm">
        <button class="on" id="cam" onclick="setPeriod('AM')">AM</button>
        <div class="ampm-div"></div>
        <button id="cpm" onclick="setPeriod('PM')">PM</button>
      </div>
    </div>
    <div class="clock-wrap">
      <canvas id="cv" width="216" height="216"></canvas>
    </div>
    <div class="brow">
      <div class="btns">
        <button class="cancel-btn" onclick="doCancel()">Cancel</button>
        <button class="ok-btn" onclick="doOk()">OK</button>
      </div>
    </div>
  </div>

  <div class="card">
    <div class="card-lbl">Enter time</div>
    <div class="kb-field">
      <label>Hour</label>
      <div class="kb-inp-row">
        <input class="kb-inp" id="kh" type="number" min="1" max="12" value="7" oninput="syncFromKb()"/>
        <div class="kb-spin">
          <button onclick="spin('h',1)">+</button>
          <div class="kb-spin-div"></div>
          <button onclick="spin('h',-1)">&minus;</button>
        </div>
      </div>
    </div>
    <div class="kb-field">
      <label>Minute</label>
      <div class="kb-inp-row">
        <input class="kb-inp" id="km" type="number" min="0" max="59" value="0" oninput="syncFromKb()"/>
        <div class="kb-spin">
          <button onclick="spin('m',1)">+</button>
          <div class="kb-spin-div"></div>
          <button onclick="spin('m',-1)">&minus;</button>
        </div>
      </div>
    </div>
    <div class="period-lbl">Period</div>
    <div class="period-row">
      <button class="period-btn on" id="kam" onclick="setPeriod('AM')">AM</button>
      <button class="period-btn"    id="kpm" onclick="setPeriod('PM')">PM</button>
    </div>
    <div class="brow">
      <div class="btns">
        <button class="cancel-btn" onclick="doCancel()">Cancel</button>
        <button class="ok-btn" onclick="doOk()">OK</button>
      </div>
    </div>
  </div>

</div>
<div class="result" id="res">
  <div class="res-time" id="res-time"></div>
  <div class="res-sub"  id="res-sub"></div>
  <div class="res-ok">&#10003; Time confirmed</div>
</div>
</div>

<script>
var H=7,M=0,period='AM',activeS='h';
var cv=document.getElementById('cv');
var ctx=cv.getContext('2d');
var CX=108,CY=108,R=92;

function draw(){
  ctx.clearRect(0,0,216,216);
  ctx.beginPath();ctx.arc(CX,CY,R,0,2*Math.PI);
  ctx.fillStyle='#ede7f6';ctx.fill();

  var items=[],selVal;
  if(activeS==='h'){
    for(var i=0;i<12;i++)items.push({v:(i===0?12:i),i:i});
    selVal=H%12;if(selVal===0)selVal=12;
  }else{
    for(var i=0;i<12;i++)items.push({v:i*5,i:i});
    selVal=Math.round(M/5)*5;if(selVal===60)selVal=0;
  }

  var total=activeS==='h'?12:60;
  var hv=activeS==='h'?selVal%12:M;
  var ha=(hv/total)*2*Math.PI-Math.PI/2;
  var tx=CX+(R-22)*Math.cos(ha),ty=CY+(R-22)*Math.sin(ha);
  ctx.beginPath();ctx.moveTo(CX,CY);ctx.lineTo(tx,ty);
  ctx.strokeStyle='#6750A4';ctx.lineWidth=2;ctx.stroke();
  ctx.beginPath();ctx.arc(CX,CY,5,0,2*Math.PI);
  ctx.fillStyle='#6750A4';ctx.fill();

  items.forEach(function(it){
    var a=(it.i/12)*2*Math.PI-Math.PI/2;
    var nx=CX+(R-22)*Math.cos(a),ny=CY+(R-22)*Math.sin(a);
    var isSel=it.v===selVal;
    ctx.beginPath();ctx.arc(nx,ny,18,0,2*Math.PI);
    ctx.fillStyle=isSel?'#6750A4':'rgba(0,0,0,0)';ctx.fill();
    ctx.fillStyle=isSel?'#fff':'#2c2c2a';
    ctx.font='500 14px system-ui,sans-serif';
    ctx.textAlign='center';ctx.textBaseline='middle';
    ctx.fillText(String(it.v),nx,ny);
  });
}

cv.addEventListener('click',function(e){
  var r=cv.getBoundingClientRect();
  var px=e.clientX-r.left,py=e.clientY-r.top;
  var dx=px-CX,dy=py-CY,dist=Math.sqrt(dx*dx+dy*dy);
  if(dist<18||dist>R+6)return;
  var a=Math.atan2(dy,dx);
  var deg=(a*180/Math.PI+90+360)%360;
  if(activeS==='h'){
    var v=Math.round(deg/30)%12;if(v===0)v=12;
    H=v;updateDisp();setActive('m');
  }else{
    M=Math.round(deg/6)%60;
    updateDisp();draw();
  }
});

function setActive(s){
  activeS=s;
  document.getElementById('dh').className='seg '+(s==='h'?'on':'off');
  document.getElementById('dm').className='seg '+(s==='m'?'on':'off');
  draw();
}

function updateDisp(){
  document.getElementById('dh').textContent=String(H);
  document.getElementById('dm').textContent=String(M).padStart(2,'0');
  document.getElementById('kh').value=H;
  document.getElementById('km').value=String(M).padStart(2,'0');
}

function setPeriod(p){
  period=p;
  document.getElementById('cam').className=(p==='AM'?'on':'');
  document.getElementById('cpm').className=(p==='PM'?'on':'');
  document.getElementById('kam').className='period-btn'+(p==='AM'?' on':'');
  document.getElementById('kpm').className='period-btn'+(p==='PM'?' on':'');
}

function spin(f,d){
  if(f==='h'){H=((H-1+d+12)%12)+1;}
  else{M=(M+d+60)%60;}
  updateDisp();draw();
}

function syncFromKb(){
  var hv=parseInt(document.getElementById('kh').value)||1;
  var mv=parseInt(document.getElementById('km').value)||0;
  H=Math.min(Math.max(hv,1),12);
  M=Math.min(Math.max(mv,0),59);
  updateDisp();draw();
}

function doOk(){
  var t=H+':'+String(M).padStart(2,'0')+' '+period;
  var h24=(period==='AM')?(H===12?0:H):(H===12?12:H+12);
  var t24=String(h24).padStart(2,'0')+':'+String(M).padStart(2,'0');
  document.getElementById('res-time').textContent=t;
  document.getElementById('res-sub').textContent='24-hour: '+t24;
  document.getElementById('res').style.display='block';
}

function doCancel(){
  document.getElementById('res').style.display='none';
}

draw();
</script>
</body>
</html>
"""

components.html(PICKER_HTML, height=560, scrolling=False)