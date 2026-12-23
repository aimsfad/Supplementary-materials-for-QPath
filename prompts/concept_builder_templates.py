# Historical source excerpts; documentation, not standalone runtime.

def concept_builder_profile(lesson: Dict[str, Any]) -> Dict[str, Any]:
    """Curated pedagogical content for professional Concept Builder outputs."""
    lid = lesson.get("id", "orientation")
    profiles = {
        "orientation": {
            "phenomenon": "A Qiskit program becomes a circuit with quantum resources, operations, measurement, and classical output.",
            "key_line": "qc = QuantumCircuit(1, 1)",
            "qiskit_meaning": "The first number allocates one qubit; the second allocates one classical bit for measurement output.",
            "analogy": "Think of the circuit as a laboratory protocol: q0 is the object being tested, the measurement is the instrument, and c0 is the notebook where the observed value is recorded.",
            "analogy_limit": "Unlike a normal protocol, the quantum state before measurement is not just a hidden classical value waiting to be revealed.",
            "misconception_test": "If a learner says 'print(qc) gives the quantum result', they are confusing the circuit diagram with execution output.",
            "takeaway": "A circuit is a structured map of quantum and classical resources, read left to right.",
            "visual_label": "q0 wire -> measurement -> c0 output",
        },
        "qubit_measurement": {
            "phenomenon": "Measurement creates one classical outcome from a quantum state in each run.",
            "key_line": "qc.measure(0, 0)",
            "qiskit_meaning": "Measure qubit 0 and store the observed classical value in classical bit 0.",
            "analogy": "Measurement is like taking one photograph of a system: you get one recorded observation, not the entire underlying description.",
            "analogy_limit": "A qubit is not a hidden coin with a fixed face already chosen before you look.",
            "misconception_test": "If a learner says measurement displays the full quantum state, they are confusing state description with classical sample.",
            "takeaway": "Before measurement we discuss state; after measurement we discuss classical outcomes.",
            "visual_label": "state before -> measurement boundary -> classical value",
        },
        "hadamard_superposition": {
            "phenomenon": "H changes the qubit state before measurement; repeated measurement then reveals a balanced pattern.",
            "key_line": "qc.h(0)",
            "qiskit_meaning": "Apply a Hadamard gate to qubit 0, preparing a state that can later produce 0 or 1 with roughly equal frequency.",
            "analogy": "H is like changing the setup of an experiment before taking samples: it changes the conditions that determine the later pattern of observations.",
            "analogy_limit": "It is not accurate to say the qubit becomes two ordinary classical bits at once.",
            "misconception_test": "If a learner says 'H directly gives 0 and 1', they are mixing up state preparation with measurement outcomes.",
            "takeaway": "H is a state-changing operation; counts appear only after measurement and repeated shots.",
            "visual_label": "|0> -- H -- measure -> counts about 50/50",
        },
        "shots_counts": {
            "phenomenon": "Counts summarize repeated measurement outcomes; small samples fluctuate and larger samples stabilize.",
            "key_line": "counts = result.get_counts()",
            "qiskit_meaning": "Collect the observed bitstring frequencies after executing the circuit many times.",
            "analogy": "Shots are like repeated trials in a science experiment: one trial is not enough to see the pattern clearly.",
            "analogy_limit": "Counts are samples, not a direct printout of the quantum state itself.",
            "misconception_test": "If a learner treats {'0': 6, '1': 4} from 10 shots as a permanent law, they are ignoring sampling variation.",
            "takeaway": "Use proportions and repeated shots to interpret probabilistic output.",
            "visual_label": "10 shots fluctuate -> 1000 shots approximates the pattern",
        },
        "cnot_correlation": {
            "phenomenon": "CNOT links a control qubit and target qubit; with H before CNOT, outcomes can become correlated.",
            "key_line": "qc.cx(0, 1)",
            "qiskit_meaning": "Use qubit 0 as the control and qubit 1 as the target. The target flips when the control is 1.",
            "analogy": "CNOT is like a conditional rule: if the control condition is active, apply the change to the target.",
            "analogy_limit": "It is not a universal copying machine for arbitrary quantum states.",
            "misconception_test": "If a learner says CNOT simply copies q0 into q1 in all cases, they are missing the conditional control-target rule.",
            "takeaway": "Read CNOT as a two-qubit relationship: control first, target second.",
            "visual_label": "H on q0 -> CNOT(q0,q1) -> 00 and 11 dominate",
        },
        "qiskit_debugging": {
            "phenomenon": "Many Qiskit errors reveal mismatches between intended circuit resources and allocated resources.",
            "key_line": "qc = QuantumCircuit(1, 1)",
            "qiskit_meaning": "Allocate one qubit and one classical bit before measuring qubit 0 into classical bit 0.",
            "analogy": "Debugging is like checking a lab checklist: do you have the object, the instrument, and a place to record the result?",
            "analogy_limit": "Fixing syntax is not enough; the correction must also match the intended circuit meaning.",
            "misconception_test": "If a learner thinks the second argument of measure(0, 0) is another qubit, they are confusing qubit indices with classical-bit indices.",
            "takeaway": "Check qubits, classical bits, indices, and measurement mapping before interpreting output.",
            "visual_label": "wrong resource count -> error -> corrected circuit",
        },
    }
    profile = profiles.get(lid, profiles["orientation"]).copy()
    profile["title"] = lesson.get("title", "Concept")
    profile["big_idea"] = lesson.get("big_idea", lesson.get("concept", ""))
    profile["misconception"] = lesson.get("misconception", profile["misconception_test"])
    profile["qiskit_code"] = lesson.get("qiskit_code", "")
    profile["check_question"] = lesson.get("check_question", "Explain the result in your own words.")
    return profile

def professional_concept_builder_output(lesson: Dict[str, Any], mode: str, attempt: str, language: str = "English") -> str:
    """Curated professional outputs for the Concept Builder.

    This avoids weak generic LLM answers and ensures every generated support
    follows a stable pedagogical structure: concept, visual meaning, code bridge,
    misconception warning, and learner action.
    """
    p = concept_builder_profile(lesson)
    arabic = language == "Arabic"
    if arabic:
        # Keep code terms in English for Qiskit clarity.
        if mode == "simpler_explanation":
            return f"""### شرح مبسّط ومنظّم

**الفكرة الأساسية:** {p['phenomenon']}

**ما يجب أن يلاحظه الطالب بصريًا:**  
{p['takeaway']}

**الربط مع Qiskit:**  
`{p['key_line']}`  
{p['qiskit_meaning']}

**تنبيه ضد سوء الفهم:**  
{p['misconception']}

**مهمة قصيرة:** اكتب بجملة واحدة: ما الذي يحدث قبل القياس؟ وما الذي لا يظهر إلا بعد القياس؟"""
        if mode == "analogy":
            return f"""### تشبيه تعليمي مضبوط

**التشبيه:**  
{p['analogy']}

**حدود التشبيه:**  
{p['analogy_limit']}

**كيف تستعمله في الفهم؟**  
استعمل التشبيه فقط لتذكّر البنية العامة، ثم ارجع دائمًا إلى الدارة والكود.

**سؤال للطالب:** أين يظهر هذا المعنى في السطر `{p['key_line']}`؟"""
        if mode == "misconception_check":
            return f"""### فحص سوء فهم

**تصريح محتمل من الطالب:**  
{p['misconception_test']}

**لماذا هذا مهم؟**  
لأنه يكشف هل الطالب يخلط بين الحالة قبل القياس، والكود، والنتيجة الكلاسيكية بعد القياس.

**سؤال تشخيصي:**  
{p['check_question']}

**إجابة جيدة يجب أن تذكر:**  
- ما الذي يتغير داخل الدارة.  
- أين يظهر ذلك في Qiskit.  
- ماذا تعني النتيجة بعد measurement/counts."""
        if mode == "mini_quiz":
            return f"""### Mini quiz

1. **Concept:** {p['check_question']}  
2. **Code reading:** ماذا يفعل السطر `{p['key_line']}`؟  
3. **Interpretation:** كيف تربط النتيجة المرئية بفكرة: {p['takeaway']}؟

**قاعدة التصحيح:** الإجابة الجيدة يجب أن تميز بين ما يحدث قبل measurement وما يظهر بعد measurement/counts."""
        if mode == "qiskit_bridge":
            return f"""### الربط مع Qiskit

**السطر المفتاحي:**  
`{p['key_line']}`

**معناه:**  
{p['qiskit_meaning']}

**كيف تقرأ الكود؟**
```python
{p['qiskit_code']}
```

**ما الذي يجب شرحه:**  
{p['takeaway']}

**سؤال متابعة:** اشرح لماذا لا يكفي النظر إلى الكود دون تفسير القياس أو counts."""
    # English professional outputs.
    if mode == "simpler_explanation":
        return f"""### Structured explanation

**Core idea.**  
{p['phenomenon']}

**What the visual is trying to show.**  
{p['takeaway']}

**Qiskit bridge.**  
`{p['key_line']}`  
{p['qiskit_meaning']}

**Misconception warning.**  
{p['misconception']}

**Learner action.**  
Write one sentence that separates *what changes before measurement* from *what is observed after measurement/counts*."""
    if mode == "analogy":
        return f"""### Careful analogy

**Analogy.**  
{p['analogy']}

**Where the analogy breaks down.**  
{p['analogy_limit']}

**How to use it productively.**  
Use the analogy only to organize the idea, then return to the circuit and the highlighted Qiskit line.

**Check yourself.**  
Where exactly does `{p['key_line']}` appear in the visual process?"""
    if mode == "misconception_check":
        return f"""### Misconception diagnosis

**Possible misconception.**  
{p['misconception_test']}

**What this misconception reveals.**  
The learner may be confusing the state before measurement, the code operation, and the classical result after measurement.

**Diagnostic question.**  
{p['check_question']}

**A strong answer should mention:**
- the circuit operation or resource being used;
- the exact Qiskit line connected to it;
- the interpretation of the result after measurement or repeated shots."""
    if mode == "mini_quiz":
        return f"""### Mini formative quiz

1. **Concept question:** {p['check_question']}  
2. **Code-reading question:** What does `{p['key_line']}` do in this lesson?  
3. **Interpretation question:** How does the visual support the idea that {p['takeaway'].lower()}?

**Scoring guide.**  
A strong response distinguishes the circuit operation from the observed measurement result and uses at least one correct Qiskit term."""
    if mode == "qiskit_bridge":
        return f"""### Code-to-concept bridge

**Key line.**  
`{p['key_line']}`

**Meaning.**  
{p['qiskit_meaning']}

**Minimal context.**
```python
{p['qiskit_code']}
```

**What to connect visually.**  
{p['takeaway']}

**Follow-up prompt.**  
Explain why reading the code is not enough unless you also interpret measurement and counts."""
    return professional_concept_builder_output(lesson, "simpler_explanation", attempt, language)

def concept_builder_svg_card(lesson: Dict[str, Any]) -> str:
    """Return a professional safe SVG-style visual card using approved templates."""
    profile = concept_builder_profile(lesson)
    title = profile["title"]
    focus = profile["takeaway"]
    label = profile["visual_label"]
    key_line = profile["key_line"]
    return f"""
    <div class='qai-builder-pro-card'>
      <div class='qai-builder-pro-head'>
        <div>
          <div class='qai-builder-kicker'>Template-generated visual support</div>
          <div class='qai-builder-title'>{title}</div>
          <div class='qai-builder-sub'>{focus}</div>
        </div>
        <div class='qai-builder-chip'>safe SVG</div>
      </div>
      <div class='qai-builder-diagram'>
        <div class='qai-node qai-node-blue'>Observe</div>
        <div class='qai-arrow'>→</div>
        <div class='qai-node qai-node-indigo'>Model</div>
        <div class='qai-arrow'>→</div>
        <div class='qai-node qai-node-teal'>Measure / interpret</div>
      </div>
      <div class='qai-builder-visual-line'>{label}</div>
      <div class='qai-builder-code-line'><b>Key Qiskit line:</b> <code>{key_line}</code></div>
      <div class='qai-builder-footer'>This card is generated from an approved lesson template, not arbitrary executable AI code.</div>
    </div>
    """
