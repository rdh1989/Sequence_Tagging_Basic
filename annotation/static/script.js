let TOKENS = [];
let TAGS = ["O","B-SOFTWARE","B-VERSION","B-SERVER","B-STEP"];

const COLORS = {
  "O": "#f0f0f0",
  "B-SOFTWARE": "#cfe8ff",
  "B-VERSION": "#d4f4dd",
  "B-SERVER": "#ffe3c8",
  "B-STEP": "#eadcff"
};

const KEYMAP = {
  "1": "O",
  "2": "B-SOFTWARE",
  "3": "B-VERSION",
  "4": "B-SERVER",
  "5": "B-STEP"
};

async function tokenize() {
  const text = document.getElementById("text").value;
  const res = await fetch("/tokenize", {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({text})
  });
  const data = await res.json();
  TOKENS = data.tokens;
  render(TOKENS, data.tags);
}

function render(tokens, tags) {
  const c = document.getElementById("tokens");
  c.innerHTML = "";

  tokens.forEach((tok,i)=>{
    const box = document.createElement("div");
    box.className="token-box";
    box.style.background=COLORS[tags[i]];

    const t = document.createElement("div");
    t.className="token-text";
    t.innerText=tok;

    const s = document.createElement("select");
    s.id=`tag_${i}`;
    TAGS.forEach(tag=>{
      const o=document.createElement("option");
      o.value=tag; o.innerText=tag;
      if(tag===tags[i]) o.selected=true;
      s.appendChild(o);
    });

    s.onchange=()=>box.style.background=COLORS[s.value];

    box.appendChild(t);
    box.appendChild(s);
    c.appendChild(box);
  });

  document.onkeydown=(e)=>{
    if(KEYMAP[e.key]) {
      const active=document.activeElement;
      if(active.tagName==="SELECT") {
        active.value=KEYMAP[e.key];
        active.dispatchEvent(new Event("change"));
      }
    }
  };
}

async function save() {
  const tags = TOKENS.map((_,i)=>document.getElementById(`tag_${i}`).value);
  await fetch("/save",{
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body:JSON.stringify({
      cr_id:document.getElementById("cr_id").value,
      tokens:TOKENS,
      tags:tags
    })
  });
  alert("Saved");
}

async function exportAll() {
  await fetch("/export");
  alert("train_v1.json created");
}
