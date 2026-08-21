// ── Config ────────────────────────────────────────────────
const API = "http://localhost:8000";

// ── Helpers ───────────────────────────────────────────────
const $ = id => document.getElementById(id);
const fmt = (date, time) => {
  const d = new Date(`${date}T${time}`);
  return d.toLocaleString("pt-BR", { dateStyle: "short", timeStyle: "short" });
};
const fmtDate = date => new Date(`${date}T00:00`).toLocaleDateString("pt-BR", { weekday: "long", day: "2-digit", month: "long" });
const fmtTime = t => t.slice(0, 5);

async function apiFetch(path, options = {}) {
  const res = await fetch(`${API}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || "Erro na requisição");
  }
  return res.json();
}

function showAlert(containerId, message, type = "success") {
  const el = $(containerId);
  el.innerHTML = `<div class="alert alert-${type}">${message}</div>`;
  setTimeout(() => { el.innerHTML = ""; }, 5000);
}

function loading(containerId, text = "Carregando...") {
  $(containerId).innerHTML = `<div class="loading-wrap"><div class="spinner"></div><p>${text}</p></div>`;
}

// ── Navigation ────────────────────────────────────────────
document.querySelectorAll("nav button").forEach(btn => {
  btn.addEventListener("click", () => {
    document.querySelectorAll("nav button").forEach(b => b.classList.remove("active"));
    document.querySelectorAll(".section").forEach(s => s.classList.remove("active"));
    btn.classList.add("active");
    $(`section-${btn.dataset.section}`).classList.add("active");
  });
});

// ═══════════════════════════════════════════════════════════
// SEÇÃO 1 — AGENDAR
// ═══════════════════════════════════════════════════════════

function maskCPF(el) {
  el.addEventListener("input", () => {
    let digits = el.value.replace(/\D/g, "").slice(0, 11);
    if (digits.length > 9) {
      el.value = digits.replace(/(\d{3})(\d{3})(\d{3})(\d{1,2})/, "$1.$2.$3-$4");
    } else if (digits.length > 6) {
      el.value = digits.replace(/(\d{3})(\d{3})(\d{1,3})/, "$1.$2.$3");
    } else if (digits.length > 3) {
      el.value = digits.replace(/(\d{3})(\d{1,3})/, "$1.$2");
    } else {
      el.value = digits;
    }
  });
}

maskCPF($("inp-cpf"));
maskCPF($("inp-search-cpf"));

let selectedSlotId = null;

async function loadSpecialties() {
  try {
    const specs = await apiFetch("/specialties/");
    const sel = $("sel-specialty");
    sel.innerHTML = '<option value="">-- Selecione --</option>' +
      specs.map(s => `<option value="${s.id}">${s.name}</option>`).join("");
  } catch (e) {
    console.error(e);
  }
}

$("sel-specialty").addEventListener("change", async function () {
  const specId = this.value;
  $("sel-professional").innerHTML = '<option value="">-- Selecione --</option>';
  $("sel-professional").disabled = true;
  $("slots-container").innerHTML = "";
  selectedSlotId = null;
  $("schedule-form").style.display = "none";

  if (!specId) return;
  try {
    const profs = await apiFetch(`/professionals/?specialty_id=${specId}`);
    $("sel-professional").innerHTML = '<option value="">-- Selecione --</option>' +
      profs.map(p => `<option value="${p.id}">${p.name} (${p.crm})</option>`).join("");
    $("sel-professional").disabled = false;
  } catch (e) {
    showAlert("schedule-alert", e.message, "error");
  }
});

$("sel-professional").addEventListener("change", async function () {
  const profId = this.value;
  $("slots-container").innerHTML = "";
  selectedSlotId = null;
  $("schedule-form").style.display = "none";

  if (!profId) return;
  loading("slots-container", "Buscando horários disponíveis...");
  try {
    const slots = await apiFetch(`/appointments/availability/${profId}`);
    if (!slots.length) {
      $("slots-container").innerHTML = `<p class="empty">Nenhum horário disponível para este profissional.</p>`;
      return;
    }

    // Agrupa por data
    const grouped = slots.reduce((acc, s) => {
      (acc[s.date] = acc[s.date] || []).push(s);
      return acc;
    }, {});

    $("slots-container").innerHTML = Object.entries(grouped).map(([date, times]) => `
      <div style="margin-bottom:1rem">
        <p style="font-weight:600;margin-bottom:.5rem;color:var(--muted);font-size:.85rem;text-transform:capitalize">
          📅 ${fmtDate(date)}
        </p>
        <div class="slots-grid">
          ${times.map(t => `
            <button class="slot-btn" data-id="${t.id}" data-date="${t.date}" data-time="${t.time_slot}">
              🕐 ${fmtTime(t.time_slot)}
            </button>`).join("")}
        </div>
      </div>`).join("");

    document.querySelectorAll(".slot-btn").forEach(btn => {
      btn.addEventListener("click", function () {
        document.querySelectorAll(".slot-btn").forEach(b => b.classList.remove("selected"));
        this.classList.add("selected");
        selectedSlotId = this.dataset.id;
        $("sel-date").value = `${fmtDate(this.dataset.date)} às ${fmtTime(this.dataset.time)}`;
        $("schedule-form").style.display = "block";
      });
    });
  } catch (e) {
    $("slots-container").innerHTML = `<p class="empty" style="color:var(--danger)">${e.message}</p>`;
  }
});

$("btn-schedule").addEventListener("click", async () => {
  const name = $("inp-name").value.trim();
  const cpf  = $("inp-cpf").value.trim();
  const profId = $("sel-professional").value;

  if (!name || !cpf || !selectedSlotId) {
    showAlert("schedule-alert", "Preencha todos os campos e selecione um horário.", "error");
    return;
  }
  try {
    await apiFetch("/appointments/", {
      method: "POST",
      body: JSON.stringify({ patient_name: name, cpf, professional_id: +profId, availability_id: +selectedSlotId }),
    });
    showAlert("schedule-alert", "✅ Consulta agendada com sucesso!");
    $("inp-name").value = "";
    $("inp-cpf").value  = "";
    $("sel-specialty").value = "";
    $("sel-professional").innerHTML = '<option value="">-- Selecione --</option>';
    $("slots-container").innerHTML = "";
    $("schedule-form").style.display = "none";
    selectedSlotId = null;
  } catch (e) {
    showAlert("schedule-alert", e.message, "error");
  }
});

// ═══════════════════════════════════════════════════════════
// SEÇÃO 2 — MEUS AGENDAMENTOS
// ═══════════════════════════════════════════════════════════
$("btn-search-cpf").addEventListener("click", async () => {
  const cpf = $("inp-search-cpf").value.trim();
  const name = $("inp-search-patient").value.trim();
  if (!cpf && !name) {
    showAlert("appt-alert", "Informe o CPF ou o nome do paciente.", "error");
    return;
  }
  loading("appointments-list", "Buscando agendamentos...");
  try {
    const params = new URLSearchParams();
    if (cpf) params.set("cpf", cpf);
    if (name) params.set("name", name);
    const list = await apiFetch(`/appointments/search?${params.toString()}`);
    renderAppointments(list);
  } catch (e) {
    $("appointments-list").innerHTML = `<p class="empty" style="color:var(--danger)">${e.message}</p>`;
  }
});

function renderAppointments(list) {
  if (!list.length) {
    $("appointments-list").innerHTML = `<p class="empty">Nenhum agendamento encontrado.</p>`;
    return;
  }
  $("appointments-list").innerHTML = list.map(a => `
    <div class="appt-card">
      <div class="info">
        <strong>👨‍⚕️ ${a.professional.name}</strong>
        <span>${a.professional.specialty.name} — ${fmt(a.availability.date, a.availability.time_slot)}</span>
        <span style="display:block;margin-top:.25rem;font-size:.8rem;color:var(--muted)">Agendado em: ${new Date(a.created_at).toLocaleString("pt-BR")}</span>
      </div>
      <span class="badge badge-${a.status === 'ativo' ? 'active' : 'canceled'}">
        ${a.status === 'ativo' ? 'Ativo' : 'Cancelado'}
      </span>
      ${a.status === 'ativo' ? `<button class="btn btn-danger btn-sm" onclick="cancelAppt(${a.id})">Cancelar</button>` : ""}
    </div>`).join("");
}

async function cancelAppt(id) {
  if (!confirm("Deseja cancelar este agendamento?")) return;
  try {
    await apiFetch(`/appointments/${id}/cancel`, { method: "PATCH" });
    showAlert("appt-alert", "Agendamento cancelado com sucesso.");
    $("btn-search-cpf").click();
  } catch (e) {
    showAlert("appt-alert", e.message, "error");
  }
}

// ═══════════════════════════════════════════════════════════
// SEÇÃO 3 — PROFISSIONAIS
// ═══════════════════════════════════════════════════════════
async function loadProfessionalsPage() {
  loading("professionals-list", "Carregando profissionais...");
  try {
    const profs = await apiFetch("/professionals/");
    renderProfessionals(profs);
  } catch (e) {
    $("professionals-list").innerHTML = `<p class="empty" style="color:var(--danger)">${e.message}</p>`;
  }
}

function renderProfessionals(profs) {
  if (!profs.length) {
    $("professionals-list").innerHTML = `<p class="empty">Nenhum profissional encontrado.</p>`;
    return;
  }
  $("professionals-list").innerHTML = profs.map(p => `
    <div class="appt-card">
      <div style="width:52px;height:52px;border-radius:50%;background:linear-gradient(135deg,var(--primary),#6366f1);
        display:flex;align-items:center;justify-content:center;color:white;font-size:1.4rem;flex-shrink:0">
        👨‍⚕️
      </div>
      <div class="info">
        <strong>${p.name}</strong>
        <span>${p.specialty.name} · ${p.crm}</span>
        ${p.email ? `<span style="display:block;font-size:.8rem;color:var(--muted)">${p.email}</span>` : ""}
      </div>
    </div>`).join("");
}

document.querySelector('[data-section="professionals"]').addEventListener("click", () => {
  loadProfessionalsPage();
  $("inp-search-name").value = "";
});

$("btn-search-name").addEventListener("click", async () => {
  const name = $("inp-search-name").value.trim();
  loading("professionals-list", "Buscando...");
  try {
    const profs = await apiFetch(`/professionals/?${name ? `name=${encodeURIComponent(name)}` : ""}`);
    renderProfessionals(profs);
  } catch (e) {
    $("professionals-list").innerHTML = `<p class="empty" style="color:var(--danger)">${e.message}</p>`;
  }
});

$("inp-search-name").addEventListener("keydown", e => { if (e.key === "Enter") $("btn-search-name").click(); });
$("inp-search-cpf").addEventListener("keydown", e => { if (e.key === "Enter") $("btn-search-cpf").click(); });
$("inp-search-patient").addEventListener("keydown", e => { if (e.key === "Enter") $("btn-search-cpf").click(); });

// ── Init ──────────────────────────────────────────────────
loadSpecialties();
