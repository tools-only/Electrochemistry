const DIM_KEYS = [
  {
    key: "memory_depth",
    label: "记忆纵深",
    legend: "长期记忆进入当前任务的程度",
    detail:
      "高：更主动调用历史偏好与长期目标。低：更就事论事，减少旧记忆干扰。",
  },
  {
    key: "evidence_bar",
    label: "证据门槛",
    legend: "对来源可信度与可验证性的要求",
    detail:
      "高：优先权威来源，评估更严谨。低：允许启发式与探索性信息。",
  },
  {
    key: "openness",
    label: "开放度",
    legend: "允许多样来源与方法的程度",
    detail:
      "高：更开放多路径探索。低：更收敛保守，减少不确定来源。",
  },
  {
    key: "autonomy",
    label: "自治强度",
    legend: "先做还是先问的倾向",
    detail:
      "高：更倾向先给方案或先执行可逆动作。低：更频繁确认后推进。",
  },
  {
    key: "decomposition",
    label: "拆解强度",
    legend: "任务结构化与契约化程度",
    detail:
      "高：更倾向拆解与阶段计划。低：更直接响应，减少结构化环节。",
  },
  {
    key: "style_sensitivity",
    label: "品味敏感",
    legend: "表达风格与偏好贴合度",
    detail:
      "高：更重视语气与风格贴合。低：更偏功能与效率。",
  },
];

const archetypes = [
  {
    id: "archivist",
    name: "档案官",
    desc: "证据优先，结论保守，记忆准入谨慎。",
    tags: ["证据优先", "结论保守", "审查严格"],
    dims: {
      memory_depth: 0.65,
      evidence_bar: 0.9,
      openness: 0.25,
      autonomy: 0.45,
      decomposition: 0.8,
      style_sensitivity: 0.35,
    },
  },
  {
    id: "pathfinder",
    name: "开路者",
    desc: "先试后收，探索多路径，推进感强。",
    tags: ["多路径", "高自治", "探索优先"],
    dims: {
      memory_depth: 0.35,
      evidence_bar: 0.4,
      openness: 0.85,
      autonomy: 0.8,
      decomposition: 0.45,
      style_sensitivity: 0.3,
    },
  },
  {
    id: "comparator",
    name: "对照者",
    desc: "拆解严格，契约先行，强调对照审查。",
    tags: ["拆解强", "契约感", "审查导向"],
    dims: {
      memory_depth: 0.55,
      evidence_bar: 0.7,
      openness: 0.4,
      autonomy: 0.5,
      decomposition: 0.9,
      style_sensitivity: 0.25,
    },
  },
  {
    id: "tuner",
    name: "调音师",
    desc: "风格贴合，偏好连续，擅长微调。",
    tags: ["风格敏感", "偏好连续", "迭代改进"],
    dims: {
      memory_depth: 0.7,
      evidence_bar: 0.5,
      openness: 0.55,
      autonomy: 0.55,
      decomposition: 0.5,
      style_sensitivity: 0.9,
    },
  },
  {
    id: "custom",
    name: "自定义原型",
    desc: "进入详细配置界面，创建你的协作原型。",
    tags: ["自创", "精细设定", "进入编辑"],
    dims: {
      memory_depth: 0.5,
      evidence_bar: 0.5,
      openness: 0.5,
      autonomy: 0.5,
      decomposition: 0.5,
      style_sensitivity: 0.5,
    },
  },
];

let selected = null;
let scenario = "ambiguity";

const cardRow = document.getElementById("cardRow");
const specList = document.getElementById("specList");
const dimensionInfo = document.getElementById("dimensionInfo");
const createDims = document.getElementById("createDims");
const previewLabel = document.getElementById("previewLabel");
const previewText = document.getElementById("previewText");
const previewVideo = document.getElementById("previewVideo");
const heroView = document.getElementById("heroView");
const detailView = document.getElementById("detailView");
const backBtn = document.getElementById("backBtn");

function renderCards() {
  cardRow.innerHTML = "";
  archetypes.forEach((card) => {
    const wrap = document.createElement("div");
    wrap.className = "card" + (selected?.id === card.id ? " selected" : "");
    wrap.innerHTML = `
      <div class="card-inner">
        <div class="card-face front">
          <div>
            <div class="card-title">${card.name}</div>
            <div class="card-desc">${card.desc}</div>
          </div>
          <div class="card-tags">
            ${card.tags.map((t) => `<span class="tag">${t}</span>`).join("")}
          </div>
        </div>
        <div class="card-face back">
          <div>
            <div class="card-title">${card.name}</div>
            <div class="card-desc">已选中，左侧可调整维度</div>
          </div>
          <div class="card-tags">
            ${Object.values(card.dims).map((v) => `<span class="tag">${v.toFixed(2)}</span>`).join("")}
          </div>
        </div>
      </div>
    `;
    wrap.addEventListener("click", () => {
      selected = card;
      renderCards();
      if (card.id === "custom") {
        heroView.classList.add("hidden");
        detailView.classList.remove("hidden");
        renderSpecs();
        updatePreview();
      }
    });
    cardRow.appendChild(wrap);
  });
}

function renderSpecs() {
  specList.innerHTML = "";
  if (!selected) {
    specList.innerHTML = "<div>请选择原型卡以显示维度</div>";
    return;
  }
  DIM_KEYS.forEach((dim) => {
    const value = selected.dims[dim.key] ?? 0;
    const item = document.createElement("div");
    item.className = "dim-card";
    item.innerHTML = `
      <div class="dim-header">
        <span>${dim.label}</span>
        <span>${value.toFixed(2)}</span>
      </div>
      <div class="dim-legend">${dim.legend}</div>
      <div class="dim-controls">
        ${[0, 0.25, 0.5, 0.75, 1].map(
          (v) =>
            `<button class="dim-button${Math.abs(v - value) < 0.01 ? " selected" : ""}" data-value="${v}">${v.toFixed(2)}</button>`
        ).join("")}
      </div>
    `;
    item.addEventListener("click", () => {
      document.querySelectorAll(".dim-card").forEach((card) => card.classList.remove("active"));
      item.classList.add("active");
      dimensionInfo.innerHTML = `
        <div class="info-title">${dim.label}</div>
        <div class="info-body">${dim.detail}</div>
      `;
    });
    item.querySelectorAll(".dim-button").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        const next = parseFloat(btn.dataset.value);
        selected.dims[dim.key] = next;
        renderSpecs();
        updatePreview();
      });
    });
    specList.appendChild(item);
  });
}

function renderCreateDims() {
  createDims.innerHTML = "";
  DIM_KEYS.forEach((dim) => {
    const row = document.createElement("label");
    row.className = "field";
    row.innerHTML = `
      <span>${dim.label}</span>
      <input data-dim="${dim.key}" type="range" min="0" max="1" step="0.01" value="0.5">
    `;
    createDims.appendChild(row);
  });
}

function updatePreview() {
  if (!selected) {
    previewLabel.textContent = "未选择原型";
    previewText.textContent = "选择原型卡后展示该维度配置下的行为预演";
    return;
  }
  previewLabel.textContent = `${selected.name} · ${scenario}`;
  const blurbs = {
    ambiguity: "面对模糊目标时的起手方式与澄清姿态。",
    research: "研究任务中对证据和来源的偏置。",
    execution: "执行任务的主动性与拆解力度。",
    review: "评审视角下的严格度与容忍度。",
  };
  previewText.textContent = blurbs[scenario] || "";

  // Placeholder: swap video source by scenario if available
  const source = previewVideo.querySelector("source");
  source.src = `./assets/video/${scenario}.mp4`;
  previewVideo.load();
}

function bindTabs() {
  document.querySelectorAll(".tab").forEach((tab) => {
    tab.addEventListener("click", () => {
      document.querySelectorAll(".tab").forEach((t) => t.classList.remove("active"));
      tab.classList.add("active");
      scenario = tab.dataset.scenario;
      updatePreview();
    });
  });
}

function bindCreateForm() {
  const form = document.getElementById("createForm");
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const data = new FormData(form);
    const name = data.get("name").toString().trim();
    if (!name) return;
    const desc = data.get("desc").toString().trim() || "自定义协作原型";
    const dims = {};
    form.querySelectorAll("input[data-dim]").forEach((input) => {
      dims[input.dataset.dim] = parseFloat(input.value);
    });
    const custom = {
      id: `custom_${Date.now()}`,
      name,
      desc,
      tags: ["自定义", "可调整"],
      dims,
    };
    archetypes.splice(archetypes.length - 1, 0, custom);
    selected = custom;
    renderCards();
    renderSpecs();
    updatePreview();
    form.reset();
    renderCreateDims();
  });
}

renderCards();
renderSpecs();
renderCreateDims();
bindTabs();
bindCreateForm();

backBtn.addEventListener("click", () => {
  detailView.classList.add("hidden");
  heroView.classList.remove("hidden");
});
