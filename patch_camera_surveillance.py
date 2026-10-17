"""
patch_camera_surveillance.py
Adds Camera Surveillance page to Traffix Dashboard.
4 patches:
  1. Camera CSS into STYLES (before closing backtick)
  2. "cameras" tab into ALL_TABS
  3. CameraSurveillance component (before SensorHealth)
  4. case "cameras" into renderPage switch
"""
fname = r'C:\Users\kabil\OneDrive\Desktop\Traffix_Traffic_Controller\frontend\src\app\TnTrafficPortal.jsx'

with open(fname, 'r', encoding='utf-8') as f:
    text = f.read()

patches_applied = 0

# ── 1. CSS: insert before closing backtick of STYLES ──────────────
CSS_ANCHOR = '.idle-btn-logout:active{transform:translateY(0);}\n`;'
CAMERA_CSS = r""".idle-btn-logout:active{transform:translateY(0);}

/* ---- CAMERA SURVEILLANCE ---- */
.cam-grid{
  display:grid;grid-template-columns:1fr 1fr;gap:10px;
  margin-bottom:16px;
}
.cam-tile{
  position:relative;border-radius:8px;overflow:hidden;
  background:#000;aspect-ratio:16/9;
  border:1.5px solid var(--border);
  transition:border-color .2s;
}
.cam-tile:hover{border-color:var(--amber);}
.cam-tile video{
  width:100%;height:100%;object-fit:cover;display:block;
}
.cam-lane-badge{
  position:absolute;top:8px;left:8px;
  background:rgba(0,0,0,0.72);backdrop-filter:blur(4px);
  border:1px solid rgba(255,255,255,0.15);
  border-radius:5px;padding:4px 10px;
  font-family:var(--mono);font-size:10px;font-weight:700;
  letter-spacing:.1em;text-transform:uppercase;
  color:#fff;display:flex;align-items:center;gap:6px;
}
.cam-lane-badge .cam-dir{
  display:inline-block;width:18px;height:18px;line-height:18px;
  text-align:center;border-radius:3px;font-size:9px;font-weight:800;
  background:var(--primary);color:#fff;
}
.cam-rec{
  position:absolute;top:8px;right:8px;
  display:flex;align-items:center;gap:5px;
  font-family:var(--mono);font-size:9px;font-weight:700;
  letter-spacing:.08em;color:#ff4444;
  background:rgba(0,0,0,0.65);backdrop-filter:blur(4px);
  border-radius:4px;padding:3px 8px;
}
.cam-rec-dot{
  width:7px;height:7px;border-radius:50%;background:#ff4444;
  animation:camBlink 1.2s infinite;
}
@keyframes camBlink{0%,100%{opacity:1}50%{opacity:0.2}}
.cam-junction-badge{
  position:absolute;bottom:8px;left:8px;
  background:rgba(0,0,0,0.72);backdrop-filter:blur(4px);
  border:1px solid rgba(255,255,255,0.12);
  border-radius:4px;padding:3px 9px;
  font-family:var(--mono);font-size:9px;font-weight:600;
  color:rgba(255,255,255,0.8);letter-spacing:.04em;
}
.cam-fullscreen-btn{
  position:absolute;bottom:8px;right:8px;
  width:28px;height:28px;border-radius:5px;
  background:rgba(0,0,0,0.6);backdrop-filter:blur(4px);
  border:1px solid rgba(255,255,255,0.18);
  color:#fff;font-size:14px;cursor:pointer;
  display:flex;align-items:center;justify-content:center;
  opacity:0;transition:opacity .2s;
}
.cam-tile:hover .cam-fullscreen-btn{opacity:1;}
.cam-fullscreen-btn:hover{background:rgba(255,255,255,0.15);}
.cam-status-bar{
  display:flex;align-items:center;gap:12px;flex-wrap:wrap;
  padding:10px 14px;background:var(--bg2);border:1px solid var(--border);
  border-radius:6px;margin-bottom:14px;
  font-family:var(--mono);font-size:10px;color:var(--text2);
}
.cam-status-dot{
  width:8px;height:8px;border-radius:50%;
  background:var(--green);
  box-shadow:0 0 6px var(--green);
  animation:camBlink 1.8s infinite;
}
.cam-junction-list{
  display:flex;flex-direction:column;gap:4px;
  max-height:400px;overflow-y:auto;
}
.cam-junction-btn{
  display:flex;align-items:center;gap:8px;
  padding:8px 10px;border:1px solid var(--border);
  border-radius:5px;background:var(--bg1);
  cursor:pointer;transition:all .15s;
  font-family:var(--mono);font-size:10px;color:var(--text1);
  text-align:left;
}
.cam-junction-btn:hover{background:var(--bg2);border-color:var(--accent);}
.cam-junction-btn.cam-active{
  background:var(--amberBg);border-color:var(--amber);
  color:var(--amber);font-weight:700;
}
:root.dark-mode .cam-junction-btn.cam-active{
  background:rgba(255,184,48,0.08);
}
.cam-timestamp{
  position:absolute;bottom:8px;left:50%;transform:translateX(-50%);
  font-family:var(--mono);font-size:9px;font-weight:600;
  color:rgba(255,255,255,0.6);letter-spacing:.05em;
  background:rgba(0,0,0,0.55);border-radius:3px;padding:2px 7px;
  pointer-events:none;
}
@media(max-width:768px){
  .cam-grid{grid-template-columns:1fr;}
}
@media(max-width:576px){
  .cam-lane-badge{font-size:8px;padding:3px 7px;}
  .cam-rec{font-size:7px;padding:2px 6px;}
}
`;"""

if CSS_ANCHOR in text:
    text = text.replace(CSS_ANCHOR, CAMERA_CSS, 1)
    patches_applied += 1
    print("1/4 Camera CSS inserted")
else:
    print("WARNING: CSS anchor not found")

# ── 2. Add "cameras" tab to ALL_TABS ──────────────────────────────
TAB_ANCHOR = '  {id:"sensors",label:"Sensor Health",ico:"\u25ce",roles:["Super Administrator","Regional Traffic Authority","Police Station Controller"]},'
TAB_NEW = '  {id:"cameras",label:"Camera Surveillance",ico:"\U0001f4f9",roles:["Super Administrator","Regional Traffic Authority","Police Station Controller","Junction Operator"]},\n' + TAB_ANCHOR

if TAB_ANCHOR in text:
    text = text.replace(TAB_ANCHOR, TAB_NEW, 1)
    patches_applied += 1
    print("2/4 Camera tab added to ALL_TABS")
else:
    print("WARNING: ALL_TABS anchor not found")

# ── 3. CameraSurveillance component (before SensorHealth) ────────
COMPONENT_ANCHOR = '/* --------------------------------------------------------------\n   SENSOR HEALTH\n-------------------------------------------------------------- */'

CAMERA_COMPONENT = r"""/* --------------------------------------------------------------
   CAMERA SURVEILLANCE
-------------------------------------------------------------- */
const LANE_VIDEOS = [
  { dir: "N", label: "North Lane", src: "/cameras/lane_north.mp4", color: "#0077CC" },
  { dir: "E", label: "East Lane",  src: "/cameras/lane_east.mp4",  color: "#1A7F4B" },
  { dir: "S", label: "South Lane", src: "/cameras/lane_south.mp4", color: "#C97D10" },
  { dir: "W", label: "West Lane",  src: "/cameras/lane_west.mp4",  color: "#B03030" },
];

function CameraSurveillance({ junctions = JUNCTIONS }) {
  const [selectedId, setSelectedId] = useState(junctions[0]?.id);
  const [camSearch, setCamSearch] = useState("");
  const videoRefs = useRef([]);
  const [liveTime, setLiveTime] = useState(new Date());

  const selJ = useMemo(
    () => junctions.find(j => j.id === selectedId) || junctions[0],
    [junctions, selectedId]
  );

  const filtered = useMemo(() => {
    const q = camSearch.trim().toLowerCase();
    if (!q) return junctions;
    return junctions.filter(j =>
      j.id.toLowerCase().includes(q) ||
      j.name.toLowerCase().includes(q) ||
      j.zone.toLowerCase().includes(q)
    );
  }, [junctions, camSearch]);

  useEffect(() => {
    const id = setInterval(() => setLiveTime(new Date()), 1000);
    return () => clearInterval(id);
  }, []);

  const toggleFullscreen = useCallback((idx) => {
    const el = videoRefs.current[idx];
    if (!el) return;
    if (document.fullscreenElement) {
      document.exitFullscreen().catch(() => {});
    } else {
      (el.closest(".cam-tile") || el).requestFullscreen().catch(() => {});
    }
  }, []);

  const timestamp = liveTime.toLocaleTimeString("en-IN", {
    hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: true
  });
  const dateStr = liveTime.toLocaleDateString("en-IN", {
    day: "2-digit", month: "short", year: "numeric"
  });

  return (
    <div className="content fade-up">
      <div className="header-row">
        <div className="page-header">
          <h1>{"\uD83D\uDCF9"} Camera Surveillance</h1>
          <div className="accent-rule" />
          <p>// JUNCTION CCTV FEEDS {"\u00B7"} 4-LANE REAL-TIME MONITORING {"\u00B7"} AI-READY VIDEO PIPELINE</p>
        </div>
      </div>

      <div className="cam-status-bar">
        <span className="cam-status-dot" />
        <span style={{ fontWeight: 700, color: "var(--green)" }}>RECORDING</span>
        <span>{"\u00B7"}</span>
        <span><b>{selJ?.id}</b> {"\u2014"} {selJ?.name}</span>
        <span>{"\u00B7"}</span>
        <span>{selJ?.zone}</span>
        <span style={{ marginLeft: "auto", color: "var(--text3)" }}>{dateStr} {"\u00B7"} {timestamp}</span>
      </div>

      <div className="g2" style={{ gap: 14 }}>
        <div style={{ gridColumn: "span 1" }}>
          <div className="panel" style={{ marginBottom: 0 }}>
            <div className="panel-head">
              <div className="panel-title">Select Junction</div>
            </div>
            <div className="panel-body" style={{ padding: "10px 12px" }}>
              <div style={{ position: "relative", marginBottom: 8 }}>
                <span style={{ position: "absolute", left: 8, top: "50%", transform: "translateY(-50%)", fontSize: 11, color: "var(--text3)", pointerEvents: "none" }}>{"\uD83D\uDD0D"}</span>
                <input
                  type="text"
                  placeholder="Search junction..."
                  value={camSearch}
                  onChange={e => setCamSearch(e.target.value)}
                  style={{ width: "100%", padding: "7px 10px 7px 26px", background: "var(--bg2)", border: "1px solid var(--border)", borderRadius: 4, fontFamily: "var(--mono)", fontSize: 10, color: "var(--text0)", outline: "none" }}
                />
              </div>
              <div className="cam-junction-list">
                {filtered.map(j => (
                  <button
                    key={j.id}
                    className={`cam-junction-btn${j.id === selectedId ? " cam-active" : ""}`}
                    onClick={() => setSelectedId(j.id)}
                  >
                    <span style={{ fontWeight: 700 }}>{j.id}</span>
                    <span style={{ flex: 1, overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>{j.name}</span>
                    <span className={`badge badge-${j.density >= 80 ? "r" : j.density >= 55 ? "y" : "g"}`} style={{ fontSize: 8 }}>{j.density}%</span>
                  </button>
                ))}
              </div>
            </div>
          </div>
        </div>

        <div style={{ gridColumn: "span 3" }}>
          <div className="cam-grid">
            {LANE_VIDEOS.map((lane, idx) => (
              <div key={lane.dir} className="cam-tile">
                <video
                  ref={el => { videoRefs.current[idx] = el; }}
                  src={lane.src}
                  autoPlay
                  muted
                  loop
                  playsInline
                />
                <div className="cam-lane-badge">
                  <span className="cam-dir" style={{ background: lane.color }}>{lane.dir}</span>
                  {lane.label}
                </div>
                <div className="cam-rec">
                  <span className="cam-rec-dot" />
                  REC
                </div>
                <div className="cam-junction-badge">{selJ?.id} {"\u00B7"} {selJ?.zone}</div>
                <div className="cam-timestamp">{timestamp}</div>
                <button
                  className="cam-fullscreen-btn"
                  onClick={() => toggleFullscreen(idx)}
                  title="Toggle fullscreen"
                >
                  {"\u26F6"}
                </button>
              </div>
            ))}
          </div>

          <div className="g4" style={{ gap: 8 }}>
            {LANE_VIDEOS.map(lane => (
              <div key={lane.dir} className="panel" style={{ marginBottom: 0 }}>
                <div className="panel-body" style={{ padding: "10px 12px", display: "flex", alignItems: "center", gap: 10 }}>
                  <span className="cam-dir" style={{ background: lane.color, display: "inline-block", width: 22, height: 22, lineHeight: "22px", textAlign: "center", borderRadius: 4, fontSize: 10, fontWeight: 800, color: "#fff", fontFamily: "var(--mono)" }}>{lane.dir}</span>
                  <div style={{ flex: 1 }}>
                    <div style={{ fontFamily: "var(--mono)", fontSize: 10, fontWeight: 700, color: "var(--text0)", marginBottom: 2 }}>{lane.label}</div>
                    <div style={{ fontFamily: "var(--mono)", fontSize: 8, color: "var(--text3)" }}>YOLOv8 Detection {"\u00B7"} 30 FPS {"\u00B7"} {selJ?.id}</div>
                  </div>
                  <span className="badge badge-g" style={{ fontSize: 8 }}>{"\u2713"} ONLINE</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

""" + COMPONENT_ANCHOR

if COMPONENT_ANCHOR in text:
    text = text.replace(COMPONENT_ANCHOR, CAMERA_COMPONENT, 1)
    patches_applied += 1
    print("3/4 CameraSurveillance component inserted")
else:
    print("WARNING: SensorHealth anchor not found")

# ── 4. Add case "cameras" to renderPage switch ───────────────────
ROUTE_ANCHOR = '      case "sensors":    return <SensorHealth junctions={junctions}/>;'
ROUTE_NEW = '      case "cameras":    return <CameraSurveillance junctions={junctions}/>;\n' + ROUTE_ANCHOR

if ROUTE_ANCHOR in text:
    text = text.replace(ROUTE_ANCHOR, ROUTE_NEW, 1)
    patches_applied += 1
    print("4/4 Camera route added to renderPage")
else:
    print("WARNING: renderPage anchor not found")

with open(fname, 'w', encoding='utf-8', newline='\n') as f:
    f.write(text)

print(f"\nDone: {patches_applied}/4 patches applied successfully.")
