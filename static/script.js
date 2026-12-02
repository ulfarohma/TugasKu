// === 1. Referensi Elemen DOM Dashboard TugasKu ===
const taskForm = document.getElementById("taskForm");
const taskIdInput = document.getElementById("taskIdInput");
const titleInput = document.getElementById("titleInput");
const courseInput = document.getElementById("courseInput");
const deadlineInput = document.getElementById("deadlineInput");
const descriptionInput = document.getElementById("descriptionInput");

const formHeading = document.getElementById("formHeading");
const formSubheading = document.getElementById("formSubheading");
const submitBtnLabel = document.getElementById("submitBtnLabel");
const cancelEditBtn = document.getElementById("cancelEditBtn");
const navAddBtn = document.getElementById("navAddBtn");

const formError = document.getElementById("formError");
const listSuccess = document.getElementById("listSuccess");
const listError = document.getElementById("listError");
const taskListEl = document.getElementById("taskList");
const emptyStateEl = document.getElementById("emptyState");
const taskCountLabel = document.getElementById("taskCountLabel");

const summaryTotal = document.getElementById("summaryTotal");
const summaryBelum = document.getElementById("summaryBelum");
const summarySedang = document.getElementById("summarySedang");
const summarySelesai = document.getElementById("summarySelesai");

// Elemen Modal Konfirmasi Hapus
const deleteModal = document.getElementById("deleteModal");
const deleteModalContent = document.getElementById("deleteModalContent");
const deleteModalBackdrop = document.getElementById("deleteModalBackdrop");
const modalTitle = document.getElementById("modalTitle");
const modalCourse = document.getElementById("modalCourse");
const modalMessage = document.getElementById("modalMessage");
const modalCloseBtn = document.getElementById("modalCloseBtn");
const modalCancelBtn = document.getElementById("modalCancelBtn");
const modalConfirmDeleteBtn = document.getElementById("modalConfirmDeleteBtn");

const ALLOWED_STATUSES = [
    "Belum Dikerjakan",
    "Sedang Dikerjakan",
    "Selesai",
];

let pendingDeleteTaskId = null;
let successTimer = null;

// === 2. Helper Tampilan Pesan Error & Sukses ===
function clearSuccess() {
    if (successTimer) {
        clearTimeout(successTimer);
        successTimer = null;
    }
    listSuccess.innerHTML = "";
    listSuccess.classList.remove("flex");
    listSuccess.classList.add("hidden");
}

function showSuccess(message) {
    clearSuccess();
    clearError(listError);

    const icon = document.createElement("span");
    icon.className = "iconify w-5 h-5 text-emerald-400 shrink-0";
    icon.setAttribute("data-icon", "lucide:check-circle-2");

    const text = document.createElement("span");
    text.className = "flex-1";
    text.textContent = message;

    const closeBtn = document.createElement("button");
    closeBtn.type = "button";
    closeBtn.setAttribute("aria-label", "Tutup pesan sukses");
    closeBtn.className = "rounded-lg p-1 text-slate-400 hover:bg-slate-800 hover:text-white transition";
    closeBtn.addEventListener("click", clearSuccess);

    const closeIcon = document.createElement("span");
    closeIcon.className = "iconify w-4 h-4";
    closeIcon.setAttribute("data-icon", "lucide:x");
    closeBtn.appendChild(closeIcon);

    listSuccess.appendChild(icon);
    listSuccess.appendChild(text);
    listSuccess.appendChild(closeBtn);
    listSuccess.classList.remove("hidden");
    listSuccess.classList.add("flex");

    // Hilangkan banner otomatis setelah 4 detik agar tampilan tetap bersih
    successTimer = setTimeout(clearSuccess, 4000);
}

function showError(element, message) {
    if (element === listError) {
        clearSuccess();
    }
    element.textContent = message;
    element.classList.remove("hidden");
}

function clearError(element) {
    element.textContent = "";
    element.classList.add("hidden");
}

function formatApiError(payload, fallbackMessage) {
    if (!payload) {
        return fallbackMessage;
    }
    if (payload.errors && typeof payload.errors === "object") {
        const messages = Object.values(payload.errors).filter(Boolean);
        if (messages.length > 0) {
            return messages.join(". ");
        }
    }
    return payload.message || fallbackMessage;
}

// === 3. Helper Komunikasi REST API (fetch + try-catch) ===
// Semua request ke backend Flask lewat fungsi ini supaya cara parsing JSON dan penanganan
// error-nya seragam di seluruh halaman (form, dropdown status, dan modal hapus).
async function apiRequest(url, options = {}) {
    const response = await fetch(url, {
        headers: { "Content-Type": "application/json" },
        ...options,
    });

    let payload = null;
    try {
        payload = await response.json();
    } catch (_parseError) {
        // Jaga-jaga kalau respons server ternyata bukan JSON yang valid
        payload = null;
    }

    // Jika status HTTP bukan 2xx atau API menandai success: false, lempar Error
    // berisi pesan spesifik dari server agar langsung ditangkap blok catch pemanggilnya.
    if (!response.ok || (payload && payload.success === false)) {
        const errMsg = formatApiError(payload, `Permintaan gagal (HTTP ${response.status})`);
        throw new Error(errMsg);
    }

    return payload;
}

// === 4. Render Kartu Ringkasan & Daftar Tugas ===
function updateSummary(summary) {
    const safeSummary = summary || {};
    summaryTotal.textContent = safeSummary.total ?? 0;
    summaryBelum.textContent = safeSummary["Belum Dikerjakan"] ?? 0;
    summarySedang.textContent = safeSummary["Sedang Dikerjakan"] ?? 0;
    summarySelesai.textContent = safeSummary["Selesai"] ?? 0;
}

function getStatusBadgeClass(status) {
    if (status === "Selesai") {
        return "bg-emerald-50 text-emerald-700 border-emerald-200";
    }
    if (status === "Sedang Dikerjakan") {
        return "bg-cyan-50 text-cyan-700 border-cyan-200";
    }
    return "bg-indigo-50 text-indigo-700 border-indigo-200";
}

function createTaskCard(task) {
    const card = document.createElement("article");
    card.className =
        "group rounded-2xl border border-slate-200 bg-white p-5 transition-all duration-300 hover:-translate-y-0.5 hover:shadow-lg hover:border-blue-200";

    // Bagian atas kartu: judul, mata kuliah, dan badge status
    const topRow = document.createElement("div");
    topRow.className = "flex flex-wrap items-start justify-between gap-3";

    const infoBlock = document.createElement("div");
    infoBlock.className = "min-w-0 flex-1";

    const courseBadge = document.createElement("span");
    courseBadge.className =
        "inline-block text-xs font-semibold text-blue-700 bg-blue-50 px-2.5 py-0.5 rounded-full";
    courseBadge.textContent = task.course;

    const titleEl = document.createElement("h3");
    titleEl.className = "mt-2 text-base font-semibold text-slate-900 break-words";
    titleEl.textContent = task.title;

    infoBlock.appendChild(courseBadge);
    infoBlock.appendChild(titleEl);

    const statusBadge = document.createElement("span");
    statusBadge.className = `inline-flex items-center gap-1.5 rounded-full border px-3 py-1 text-xs font-semibold ${getStatusBadgeClass(task.status)}`;
    if (task.status === "Sedang Dikerjakan") {
        const pulseIcon = document.createElement("span");
        pulseIcon.className = "iconify w-3.5 h-3.5 animate-pulse";
        pulseIcon.setAttribute("data-icon", "lucide:loader");
        statusBadge.appendChild(pulseIcon);
    }
    const statusText = document.createElement("span");
    statusText.textContent = task.status;
    statusBadge.appendChild(statusText);

    topRow.appendChild(infoBlock);
    topRow.appendChild(statusBadge);
    card.appendChild(topRow);

    // Deskripsi opsional
    if (task.description) {
        const descEl = document.createElement("p");
        descEl.className = "mt-2.5 text-sm text-slate-600 break-words";
        descEl.textContent = task.description;
        card.appendChild(descEl);
    }

    // Bagian bawah kartu: deadline & kontrol status / edit / hapus
    const footerRow = document.createElement("div");
    footerRow.className =
        "mt-4 pt-3.5 border-t border-slate-100 flex flex-wrap items-center justify-between gap-3";

    const deadlineEl = document.createElement("div");
    deadlineEl.className = "inline-flex items-center gap-1.5 text-xs font-medium text-slate-500";
    const calIcon = document.createElement("span");
    calIcon.className = "iconify w-4 h-4 text-cyan-600";
    calIcon.setAttribute("data-icon", "lucide:calendar");
    const deadlineText = document.createElement("span");
    deadlineText.textContent = `Deadline: ${task.deadline}`;
    deadlineEl.appendChild(calIcon);
    deadlineEl.appendChild(deadlineText);

    const controls = document.createElement("div");
    controls.className = "flex flex-wrap items-center gap-2";

    // Dropdown ubah status (PATCH /api/tasks/<id>/status)
    const statusSelect = document.createElement("select");
    statusSelect.setAttribute("aria-label", `Ubah status ${task.title}`);
    statusSelect.className =
        "rounded-lg border border-slate-200 bg-white px-2.5 py-1.5 text-xs font-medium text-slate-700 focus:border-blue-600 focus:outline-none";

    ALLOWED_STATUSES.forEach((statusOption) => {
        const opt = document.createElement("option");
        opt.value = statusOption;
        opt.textContent = statusOption;
        if (statusOption === task.status) {
            opt.selected = true;
        }
        statusSelect.appendChild(opt);
    });

    statusSelect.addEventListener("change", () => {
        handleStatusChange(task.id, statusSelect.value, statusSelect, task.status);
    });

    // Tombol Edit detail tugas
    const editBtn = document.createElement("button");
    editBtn.type = "button";
    editBtn.className =
        "rounded-lg border border-slate-200 bg-white hover:bg-blue-50 hover:border-blue-200 hover:text-blue-700 px-3 py-1.5 text-xs font-medium text-slate-700 transition";
    editBtn.textContent = "Edit";
    editBtn.addEventListener("click", () => startEditTask(task));

    // Tombol Hapus (membuka Modal Konfirmasi)
    const deleteBtn = document.createElement("button");
    deleteBtn.type = "button";
    deleteBtn.className =
        "rounded-lg border border-red-200 bg-white hover:bg-red-50 px-3 py-1.5 text-xs font-medium text-red-600 transition";
    deleteBtn.textContent = "Hapus";
    deleteBtn.addEventListener("click", () => openDeleteModal(task));

    controls.appendChild(statusSelect);
    controls.appendChild(editBtn);
    controls.appendChild(deleteBtn);

    footerRow.appendChild(deadlineEl);
    footerRow.appendChild(controls);
    card.appendChild(footerRow);

    return card;
}

function renderTasks(tasks) {
    taskListEl.innerHTML = "";
    taskCountLabel.textContent = `${tasks.length} tugas`;

    if (tasks.length === 0) {
        emptyStateEl.classList.remove("hidden");
        return;
    }

    emptyStateEl.classList.add("hidden");
    tasks.forEach((task) => {
        taskListEl.appendChild(createTaskCard(task));
    });
}

// === 5. Muat Data Tugas dari Backend Flask ===
async function loadTasks() {
    clearError(listError);
    try {
        const result = await apiRequest("/api/tasks");
        renderTasks(result.data || []);
        updateSummary(result.summary);
    } catch (error) {
        showError(listError, error.message || "Gagal memuat daftar tugas dari server.");
    }
}

// === 6. Mode Form Tambah vs Edit Tugas ===
function resetFormMode() {
    taskForm.reset();
    taskIdInput.value = "";
    formHeading.textContent = "Tambah Tugas Baru";
    formSubheading.textContent = "Tugas baru otomatis berstatus Belum Dikerjakan.";
    submitBtnLabel.textContent = "Tambah Tugas";
    cancelEditBtn.classList.add("hidden");
    clearError(formError);
}

function startEditTask(task) {
    clearError(formError);
    taskIdInput.value = String(task.id);
    titleInput.value = task.title;
    courseInput.value = task.course;
    deadlineInput.value = task.deadline;
    descriptionInput.value = task.description || "";

    formHeading.textContent = "Edit Detail Tugas";
    formSubheading.textContent = "Mengedit detail tidak akan mengubah status tugas.";
    submitBtnLabel.textContent = "Simpan Perubahan";
    cancelEditBtn.classList.remove("hidden");
    titleInput.focus();
    window.scrollTo({ top: 0, behavior: "smooth" });
}

taskForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    clearError(formError);
    clearError(listError);

    const payload = {
        title: titleInput.value.trim(),
        course: courseInput.value.trim(),
        deadline: deadlineInput.value,
        description: descriptionInput.value.trim(),
    };

    const editingId = taskIdInput.value;

    try {
        let result;
        // Satu form dipakai bergantian untuk tambah dan edit: jika ada editingId pakai PUT,
        // kalau kosong berarti bikin tugas baru pakai POST.
        if (editingId) {
            result = await apiRequest(`/api/tasks/${editingId}`, {
                method: "PUT",
                body: JSON.stringify(payload),
            });
        } else {
            result = await apiRequest("/api/tasks", {
                method: "POST",
                body: JSON.stringify(payload),
            });
        }
        resetFormMode();
        await loadTasks();
        showSuccess(result.message || "Perubahan tugas berhasil disimpan.");
    } catch (error) {
        // Kalau validasi backend menolak (misal 400), tampilkan pesannya di form tanpa menghapus ketikan user
        showError(formError, error.message);
    }
});

cancelEditBtn.addEventListener("click", resetFormMode);

navAddBtn.addEventListener("click", () => {
    resetFormMode();
    titleInput.focus();
    titleInput.scrollIntoView({ behavior: "smooth", block: "center" });
});

// === 7. Perubahan Status Tugas (PATCH /api/tasks/<id>/status) ===
async function handleStatusChange(taskId, newStatus, selectEl, previousStatus) {
    clearError(listError);
    try {
        const result = await apiRequest(`/api/tasks/${taskId}/status`, {
            method: "PATCH",
            body: JSON.stringify({ status: newStatus }),
        });
        await loadTasks();
        showSuccess(result.message || "Status tugas berhasil diperbarui.");
    } catch (error) {
        // Kalau update status gagal di backend, kembalikan dropdown ke posisi semula
        // supaya tampilan di browser tetap jujur sesuai isi database.
        selectEl.value = previousStatus;
        showError(listError, error.message);
    }
}

// === 8. Logika Modal Konfirmasi Hapus (modal-closed -> modal-open + setTimeout) ===
function openDeleteModal(task) {
    pendingDeleteTaskId = task.id;
    modalTitle.textContent = task.title;
    modalCourse.textContent = `Mata Kuliah: ${task.course}`;
    modalMessage.textContent =
        "Apakah Anda yakin ingin menghapus tugas ini secara permanen dari daftar?";

    deleteModal.classList.remove("modal-closed");
    deleteModal.classList.add("modal-open");

    setTimeout(() => {
        deleteModalContent.classList.remove("modal-content-closed");
        deleteModalContent.classList.add("modal-content-open");
    }, 10);
}

function closeDeleteModal() {
    pendingDeleteTaskId = null;
    deleteModalContent.classList.remove("modal-content-open");
    deleteModalContent.classList.add("modal-content-closed");

    setTimeout(() => {
        deleteModal.classList.remove("modal-open");
        deleteModal.classList.add("modal-closed");
    }, 200);
}

async function confirmDeleteTask() {
    if (!pendingDeleteTaskId) {
        return;
    }

    const idToDelete = pendingDeleteTaskId;
    clearError(listError);

    try {
        const result = await apiRequest(`/api/tasks/${idToDelete}`, { method: "DELETE" });
        if (taskIdInput.value === String(idToDelete)) {
            resetFormMode();
        }
        closeDeleteModal();
        await loadTasks();
        showSuccess(result.message || "Tugas berhasil dihapus.");
    } catch (error) {
        closeDeleteModal();
        showError(listError, error.message);
    }
}

modalCloseBtn.addEventListener("click", closeDeleteModal);
modalCancelBtn.addEventListener("click", closeDeleteModal);
deleteModalBackdrop.addEventListener("click", closeDeleteModal);
modalConfirmDeleteBtn.addEventListener("click", confirmDeleteTask);

// === 9. Muat Data Awal Saat Halaman Dibuka ===
document.addEventListener("DOMContentLoaded", loadTasks);
