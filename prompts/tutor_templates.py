# Historical source excerpts; documentation, not standalone runtime.

def resolve_response_language(
    student_input: str = "",
    student_profile: Optional[Dict[str, Any]] = None,
    lesson_context: Optional[Dict[str, Any]] = None,
) -> str:
    # Highest priority: explicit UI language selection passed in lesson_context.
    ctx_lang = _normalize_language(str((lesson_context or {}).get("response_language", "")))
    if ctx_lang != "Auto-detect":
        return ctx_lang
    # Second priority: learner profile preference, if later added to the database/UI.
    prof_lang = _normalize_language(str((student_profile or {}).get("preferred_language", "")))
    if prof_lang != "Auto-detect":
        return prof_lang
    # Auto-detect from the student's free text.
    if _contains_arabic(student_input):
        return "Arabic"
    return "English"

def system_prompt(response_language: str = "English") -> str:
    language_rule = (
        f"Respond in {response_language}. Respect the learner's requested language. "
        "If the learner asks in Arabic, answer in clear Modern Standard Arabic while keeping technical terms such as qubit, gate, measurement, counts, and Qiskit when useful. "
        "Do not switch back to English unless the learner requests it."
    )
    return (
        "You are an educational AI tutor for an introductory quantum programming pilot study. "
        "The learner is a computer science student using Qiskit. Use concise, accurate explanations. "
        "Support conceptual scaffolding, guided Qiskit examples, formative feedback, exercise generation, "
        "and reflection. Do not encourage copying generated answers. When solving, first provide hints, "
        "questions, and partial reasoning. Encourage the learner to explain the circuit before giving a final answer. "
        "When giving code, keep it minimal and Qiskit-oriented. Avoid unsupported claims about real hardware. "
        + language_rule
    )

def build_prompt(
    task: str,
    concept: str,
    student_input: str,
    student_profile: Optional[Dict[str, Any]] = None,
    lesson_context: Optional[Dict[str, Any]] = None,
) -> str:
    profile_json = json.dumps(student_profile or {}, ensure_ascii=False, indent=2)
    lesson_json = json.dumps(lesson_context or {}, ensure_ascii=False, indent=2)
    response_language = resolve_response_language(student_input, student_profile, lesson_context)
    language_extra = ""
    if response_language == "Arabic":
        language_extra = "اكتب الرد بالعربية الفصحى المبسطة. حافظ على المصطلحات التقنية الأساسية عند الحاجة مثل qubit و gate و measurement و Qiskit. لا تقدم الحل النهائي مباشرة؛ ابدأ بتلميحات وأسئلة موجهة."
    elif response_language == "French":
        language_extra = "Réponds en français clair et pédagogique. Garde les termes techniques essentiels si nécessaire. Commence par des indices et un raisonnement guidé avant la réponse complète."
    return f"""
Task: {task}
Concept focus: {concept}
Response language: {response_language}
{language_extra}

Student profile and progress:
{profile_json}

Relevant lesson context:
{lesson_json}

Student input:
{student_input or '[No free text provided]'}

Response requirements:
- Keep the explanation suitable for an introductory learner.
- Use a layered learning sequence inspired by high-quality quantum learning modules: intuition -> circuit model -> Qiskit line -> measurement/counts interpretation -> misconception check.
- If pedagogical_mode or concept_flow is provided, use it explicitly and keep the response aligned with the current lesson.
- Do not replace the learner's reasoning: start with diagnosis, a Socratic question, or a hint when the task requests it.
- If the task asks for feedback, identify strengths and one or two precise improvements.
- If the task asks for exercise generation, generate one short exercise and one reflective question; do not provide the full solution immediately.
- Include a Qiskit snippet only if it helps, and keep it minimal.
- End with a reflective prompt that requires the learner to write something in their own words.
- Strictly use the requested response language above.
""".strip()

def local_fallback(task: str, concept: str, student_input: str = "", response_language: str = "English") -> str:
    task_lower = task.lower()
    if response_language == "Arabic" or _contains_arabic(student_input):
        base = (
            f"محور المفهوم: {concept}\n\n"
            "طريقة مفيدة للتفكير في هذا الموضوع هي تحليل الدارة على أربع خطوات:\n"
            "1. حدّد عدد الـ qubits والـ classical bits؛\n"
            "2. حدّد البوابة أو العملية المطبقة؛\n"
            "3. اشرح ماذا يتغير قبل القياس measurement؛\n"
            "4. فسّر المخرجات الكلاسيكية بعد القياس اعتمادًا على counts.\n\n"
        )
        if "exercise" in task_lower:
            return base + (
                "تمرين تدريبي: أنشئ دارة Qiskit صغيرة مرتبطة بهذا المفهوم، ثم اكتب ما تتوقعه قبل القياس، "
                "وبعدها اشرح كيف يجب أن تظهر نتائج counts بعد عدة shots.\n\n"
                "سؤال تأملي: أي جزء من الدارة يفسر توزيع المخرجات المتوقع؟"
            )
        if "check" in task_lower or "feedback" in task_lower:
            return base + (
                "تغذية راجعة: يجب أن يذكر شرحك بوضوح حالة النظام قبل القياس والنتيجة الكلاسيكية بعد القياس. "
                "إذا استعملت كود Qiskit، تأكد من عدد classical bits ومن تطابق indices في measurement.\n\n"
                "سؤال تأملي: أعد كتابة إجابتك مستعملًا المصطلحات: state و measurement و counts."
            )
        if "debug" in task_lower or "interpret" in task_lower:
            return base + (
                "تلميح للتصحيح: تأكد أن الدارة تحتوي عددًا كافيًا من classical bits، وأن البوابات تستعمل indices صحيحة، "
                "وأن measurement يربط كل qubit بالـ classical bit المناسب.\n\n"
                "مثال بسيط:\n```python\nfrom qiskit import QuantumCircuit\nqc = QuantumCircuit(1, 1)\nqc.measure(0, 0)\n```\n\n"
                "سؤال تأملي: أي index يمثل qubit وأي index يمثل classical bit؟"
            )
        return base + (
            "شرح موجه: اربط المفهوم بدارة Qiskit صغيرة. اسأل نفسك: ماذا تجهز الدارة؟ ماذا نقيس؟ "
            "وكيف نفسر counts الناتجة؟\n\n"
            "سؤال تأملي: اشرح هذا المفهوم بكلماتك قبل طلب الحل الكامل."
        )

    task_lower = task.lower()
    base = (
        f"Concept focus: {concept}\n\n"
        "A useful way to approach this topic is to inspect the circuit in four steps:\n"
        "1. identify the qubits and classical bits;\n"
        "2. identify the gate or operation being applied;\n"
        "3. explain what changes before measurement;\n"
        "4. interpret the classical output after measurement.\n\n"
    )
    if "exercise" in task_lower:
        return base + (
            "Practice exercise: Build a small Qiskit circuit related to this concept, write what you expect before measurement, "
            "then describe what the measurement counts should show after repeated shots.\n\n"
            "Reflective prompt: What part of the circuit explains the expected output distribution?"
        )
    if "check" in task_lower or "feedback" in task_lower:
        return base + (
            "Formative feedback: Your explanation should explicitly mention the state before measurement and the classical result after measurement. "
            "If you used Qiskit code, verify the number of classical bits and the measurement indices.\n\n"
            "Reflective prompt: Rewrite your answer using the terms state, measurement, and counts where appropriate."
        )
    if "debug" in task_lower or "interpret" in task_lower:
        return base + (
            "Debugging hint: Check whether the circuit allocates enough classical bits, whether gates use valid qubit indices, "
            "and whether measurement maps qubits to classical bits correctly.\n\n"
            "Example:\n```python\nfrom qiskit import QuantumCircuit\nqc = QuantumCircuit(1, 1)\nqc.measure(0, 0)\n```\n\n"
            "Reflective prompt: Which index refers to the qubit and which index refers to the classical bit?"
        )
    return base + (
        "Guided explanation: connect the concept to a minimal Qiskit circuit. Ask what the circuit prepares, what is measured, "
        "and how the resulting counts should be interpreted.\n\n"
        "Reflective prompt: Explain this concept in your own words before asking for a complete solution."
    )
