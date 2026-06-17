import streamlit as st
import re

st.set_page_config(page_title="Firmware Optimization Agent", layout="wide")

st.title("⚙️ Firmware Optimization Agent")
st.subheader("Analyze and Refactor Embedded Firmware Code (Offline Tool)")

st.write("""
Paste your firmware code below. This tool will detect common inefficiencies,
memory risks, and timing issues, then suggest an optimized version.
""")

code_input = st.text_area("📥 Input Firmware Code", height=300)

def analyze_code(code: str):
    issues = []

    # Rule-based checks
    if "while True" in code and "sleep" not in code:
        issues.append("⚠️ Potential infinite loop without delay (CPU overuse risk)")

    if "malloc" in code and "free" not in code:
        issues.append("⚠️ Possible memory leak: malloc used without free")

    if re.search(r"\bdelay\(\d+\)", code):
        issues.append("ℹ️ Blocking delay detected (may affect real-time performance)")

    if "global" in code:
        issues.append("⚠️ Use of global variables may cause concurrency issues")

    if "printf" in code:
        issues.append("ℹ️ Debug printing detected (remove in production firmware)")

    if not issues:
        issues.append("✅ No major issues detected. Code looks clean.")

    return issues


def optimize_code(code: str):
    optimized = code

    # Add non-blocking delay suggestion
    optimized = optimized.replace("while True:", "while True:\n    # optimized loop")

    # Suggest watchdog comment
    if "while True" in optimized:
        optimized += "\n\n# Suggestion: Add watchdog timer for reliability"

    # Replace blocking delay hint
    optimized = re.sub(r"delay\((\d+)\)", r"non_blocking_delay(\1)", optimized)

    return optimized


if st.button("🚀 Analyze & Optimize"):
    if code_input.strip() == "":
        st.warning("Please paste firmware code first.")
    else:
        st.markdown("## 🔍 Issues Detected")
        issues_found = analyze_code(code_input)
        for i in issues_found:
            st.write(i)

        st.markdown("## ⚡ Optimized Code Suggestion")
        st.code(optimize_code(code_input), language="python")

        st.success("Optimization complete!")