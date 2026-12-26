"use strict";

// =====================================
// DB Intelligence - Frontend Controller
// =====================================

const API_BASE_URL = "http://127.0.0.1:8000";


// =====================================
// عناصر الصفحة
// =====================================

const studentsCount = document.getElementById("students-count");
const coursesCount = document.getElementById("courses-count");
const tablesCount = document.getElementById("tables-count");
const systemStatus = document.getElementById("system-status");

const connectionStatus = document.getElementById("connection-status");
const connectionText = document.getElementById("connection-text");


// =====================================
// API Request
// =====================================

async function apiRequest(endpoint, options = {}) {

    const response = await fetch(`${API_BASE_URL}${endpoint}`, options);

    if (!response.ok) {

        const errorData = await response.json().catch(() => ({}));

        throw new Error(
            errorData.detail || `API Error: ${response.status}`
        );

    }

    return await response.json();

}


// =====================================
// Extract Data
// =====================================

function extractList(response, possibleKeys = []) {

    if (Array.isArray(response)) {
        return response;
    }

    if (!response || typeof response !== "object") {
        return [];
    }

    if (Array.isArray(response.data)) {
        return response.data;
    }

    if (Array.isArray(response.results)) {
        return response.results;
    }

    for (const key of possibleKeys) {

        if (Array.isArray(response[key])) {
            return response[key];
        }

    }

    return [];

}


// =====================================
// Connection Status
// =====================================

function updateConnectionStatus(isOnline) {

    connectionStatus.classList.remove("online", "offline");

    if (isOnline) {

        connectionStatus.classList.add("online");
        connectionText.textContent = "متصل بالخادم";

    } else {

        connectionStatus.classList.add("offline");
        connectionText.textContent = "غير متصل بالخادم";

    }

}


// =====================================
// Load Students
// =====================================

async function loadStudents() {

    try {

        const response = await apiRequest("/students");

        const students = extractList(response, ["students"]);

        studentsCount.textContent = students.length;

        renderStudents(students);

        return students;

    } catch (error) {

        studentsCount.textContent = "--";

        document.getElementById("students-table").innerHTML =
            `<tr><td colspan="4">تعذر تحميل بيانات الطلاب</td></tr>`;

        document.getElementById("dashboard-students").innerHTML =
            `<tr><td colspan="4">تعذر تحميل البيانات</td></tr>`;

        throw error;

    }

}


// =====================================
// Render Students
// =====================================

function renderStudents(students) {

    const fullTable = document.getElementById("students-table");

    const dashboardTable = document.getElementById("dashboard-students");

    if (students.length === 0) {

        fullTable.innerHTML =
            `<tr><td colspan="4">لا توجد بيانات للطلاب</td></tr>`;

        dashboardTable.innerHTML =
            `<tr><td colspan="4">لا توجد بيانات للطلاب</td></tr>`;

        return;

    }

    const rows = students.map(student => {

        const id = student.id ?? "-";
        const name = student.name ?? "-";
        const department = student.department ?? "-";
        const grade = student.grade ?? "-";

        return `
            <tr>
                <td>${escapeHTML(id)}</td>
                <td>${escapeHTML(name)}</td>
                <td>${escapeHTML(department)}</td>
                <td>${escapeHTML(grade)}</td>
            </tr>
        `;

    }).join("");

    fullTable.innerHTML = rows;

    dashboardTable.innerHTML = students
        .slice(0, 5)
        .map(student => {

            return `
                <tr>
                    <td>${escapeHTML(student.id ?? "-")}</td>
                    <td>${escapeHTML(student.name ?? "-")}</td>
                    <td>${escapeHTML(student.department ?? "-")}</td>
                    <td>${escapeHTML(student.grade ?? "-")}</td>
                </tr>
            `;

        }).join("");

}


// =====================================
// Add New Student
// =====================================

const addStudentForm = document.getElementById("add-student-form");

const studentMessage = document.getElementById("student-message");

const addStudentButton = document.getElementById("add-student-button");

if (addStudentForm) {

    addStudentForm.addEventListener("submit", async function(event) {

        event.preventDefault();

        const name = document.getElementById("student-name").value.trim();

        const department = document.getElementById("student-department").value.trim();

        const gradeValue = document.getElementById("student-grade").value.trim();

        if (!name || !department) {

            showStudentMessage("يرجى إدخال اسم الطالب والقسم", "error");

            return;

        }

        const studentData = {
            name: name,
            department: department,
            grade: gradeValue === "" ? null : Number(gradeValue)
        };

        try {

            addStudentButton.disabled = true;

            addStudentButton.textContent = "جارٍ الإضافة...";

            showStudentMessage("جارٍ حفظ بيانات الطالب...", "");

            await apiRequest("/students", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(studentData)

            });

            showStudentMessage("تمت إضافة الطالب بنجاح", "success");

            addStudentForm.reset();

            await loadStudents();

        } catch (error) {

            showStudentMessage(
                error.message || "حدث خطأ أثناء إضافة الطالب",
                "error"
            );

        } finally {

            addStudentButton.disabled = false;

            addStudentButton.textContent = "إضافة الطالب";

        }

    });

}


// =====================================
// Student Message
// =====================================

function showStudentMessage(message, type) {

    if (!studentMessage) {
        return;
    }

    studentMessage.textContent = message;

    studentMessage.className = type;

}


// =====================================
// Load Courses
// =====================================

async function loadCourses() {

    try {

        const response = await apiRequest("/courses");

        const courses = extractList(response, ["courses"]);

        coursesCount.textContent = courses.length;

        renderCourses(courses);

        return courses;

    } catch (error) {

        coursesCount.textContent = "--";

        document.getElementById("courses-table").innerHTML =
            `<tr><td colspan="3">تعذر تحميل المواد الدراسية</td></tr>`;

        throw error;

    }

}


// =====================================
// Render Courses
// =====================================

function renderCourses(courses) {

    const table = document.getElementById("courses-table");

    if (courses.length === 0) {

        table.innerHTML =
            `<tr><td colspan="3">لا توجد مواد دراسية</td></tr>`;

        return;

    }

    table.innerHTML = courses.map(course => {

        return `
            <tr>
                <td>${escapeHTML(course.id ?? "-")}</td>
                <td>${escapeHTML(course.course_name ?? "-")}</td>
                <td>${escapeHTML(course.hours ?? "-")}</td>
            </tr>
        `;

    }).join("");

}


// =====================================
// Load Summary
// =====================================

async function loadSummary() {

    try {

        const summary = await apiRequest("/summary");

        console.log("Database Summary:", summary);

        return summary;

    } catch (error) {

        console.error("Summary Error:", error);

        throw error;

    }

}


// =====================================
// Load Allowed Tables
// =====================================

async function loadTables() {

    try {

        const response = await apiRequest("/tables");

        const tables = extractList(response, ["tables"]);

        tablesCount.textContent = tables.length;

        return tables;

    } catch (error) {

        tablesCount.textContent = "--";

        throw error;

    }

}


// =====================================
// Load System Information
// =====================================

async function loadSystem() {

    try {

        const response = await apiRequest("/system");

        console.log("System Information:", response);

        return response;

    } catch (error) {

        console.error("System Error:", error);

        throw error;

    }

}


// =====================================
// Check API Health
// =====================================

async function checkHealth() {

    try {

        const response = await apiRequest("/health");

        updateConnectionStatus(true);

        systemStatus.textContent = "يعمل";

        console.log("API Health:", response);

        return true;

    } catch (error) {

        updateConnectionStatus(false);

        systemStatus.textContent = "متوقف";

        return false;

    }

}


// =====================================
// Refresh All Data
// =====================================

async function refreshDashboard() {

    const results = await Promise.allSettled([

        checkHealth(),

        loadStudents(),

        loadCourses(),

        loadTables(),

        loadSummary(),

        loadSystem()

    ]);

    const failures = results.filter(
        result => result.status === "rejected"
    );

    if (failures.length > 0) {

        console.warn("Some API requests failed:", failures);

    }

}


// =====================================
// HTML Security
// =====================================

function escapeHTML(value) {

    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");

}


// =====================================
// AI Assistant
// =====================================

const chatForm = document.getElementById("chat-form");

const chatInput = document.getElementById("chat-input");

const chatMessages = document.getElementById("chat-messages");

const chatSendButton = document.getElementById("chat-send-button");


// إضافة رسالة إلى المحادثة

function addChatMessage(message, sender) {

    const messageBox = document.createElement("div");

    messageBox.className =
        sender === "user"
            ? "chat-message user-message"
            : "chat-message assistant-message";

    const label = document.createElement("div");

    label.className = "message-label";

    label.textContent =
        sender === "user"
            ? "أنت"
            : "المساعد الذكي";

    const content = document.createElement("div");

    content.className = "message-content";

    content.textContent = message;

    messageBox.appendChild(label);

    messageBox.appendChild(content);

    chatMessages.appendChild(messageBox);

    chatMessages.scrollTop = chatMessages.scrollHeight;

    return messageBox;

}


// إرسال السؤال إلى الذكاء الاصطناعي

async function sendQuestion(question) {

    question = question.trim();

    if (!question) {
        return;
    }

    // عرض سؤال المستخدم

    addChatMessage(question, "user");

    chatInput.value = "";

    chatSendButton.disabled = true;

    chatSendButton.textContent = "جارٍ التحليل...";


    // رسالة انتظار

    const loadingMessage = addChatMessage(
        "جارٍ تحليل السؤال والبحث في قاعدة البيانات...",
        "assistant"
    );

    loadingMessage.classList.add("loading-message");


    try {

        // إرسال السؤال إلى Backend

        const response = await apiRequest("/ask", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question: question
            })

        });


        // حذف رسالة الانتظار

        loadingMessage.remove();


        // عرض الإجابة

        const answer =
            response.answer ||
            response.message ||
            "لم يتم العثور على إجابة.";

        addChatMessage(answer, "assistant");


        console.log("AI Response:", response);


    } catch (error) {

        loadingMessage.remove();

        addChatMessage(
            "حدث خطأ أثناء الاتصال بالمساعد الذكي: " + error.message,
            "assistant"
        );

        console.error("AI Assistant Error:", error);

    } finally {

        chatSendButton.disabled = false;

        chatSendButton.textContent = "إرسال";

        chatInput.focus();

    }

}


// حدث إرسال السؤال

if (chatForm) {

    chatForm.addEventListener("submit", function(event) {

        event.preventDefault();

        sendQuestion(chatInput.value);

    });

}


// =====================================
// Suggested Questions
// =====================================

const suggestionButtons = document.querySelectorAll(".suggestion-btn");

suggestionButtons.forEach(button => {

    button.addEventListener("click", function() {

        const question = this.dataset.question;

        sendQuestion(question);

    });

});


// =====================================
// Navigation
// =====================================

const navigationButtons = document.querySelectorAll(".nav-link");

const sections = document.querySelectorAll(".page-section");

const pageTitle = document.getElementById("page-title");

const pageNames = {

    dashboard: "لوحة التحكم",

    students: "الطلاب",

    courses: "المواد الدراسية",

    assistant: "المساعد الذكي",

    reports: "التقارير",

    settings: "الإعدادات"

};


function showSection(sectionId) {

    sections.forEach(section => {

        section.classList.remove("active");

    });

    navigationButtons.forEach(button => {

        button.classList.remove("active");

    });

    const selectedSection = document.getElementById(sectionId);

    if (!selectedSection) {
        return;
    }

    selectedSection.classList.add("active");

    const selectedButton = document.querySelector(
        `.nav-link[data-section="${sectionId}"]`
    );

    if (selectedButton) {
        selectedButton.classList.add("active");
    }

    pageTitle.textContent =
        pageNames[sectionId] || "DB Intelligence";

}


// Navigation Click Events

navigationButtons.forEach(button => {

    button.addEventListener("click", event => {

        event.preventDefault();

        const sectionId = button.dataset.section;

        showSection(sectionId);

    });

});


// Dashboard View All Buttons

document.querySelectorAll("[data-go]").forEach(button => {

    button.addEventListener("click", () => {

        showSection(button.dataset.go);

    });

});


// =====================================
// Refresh Button
// =====================================

const refreshButton = document.getElementById("refresh-button");

if (refreshButton) {

    refreshButton.addEventListener("click", refreshDashboard);

}


// =====================================
// Application Start
// =====================================

document.addEventListener("DOMContentLoaded", () => {

    refreshDashboard();

    console.log("DB Intelligence Frontend Started");

});