import streamlit as st

from grade_analyzer import calculate_sgpa
from grading_config import GRADING_SCALE, PASSING_PERCENTAGE


SUBJECT_FIELDS = (
    "subject_name",
    "marks_obtained",
    "maximum_marks",
    "credit",
)


def clear_calculation():
    st.session_state["calculation"] = None


def add_subject():
    st.session_state["subject_count"] += 1
    clear_calculation()


def remove_subject(index):
    count = st.session_state["subject_count"]
    for row in range(index, count - 1):
        for field in SUBJECT_FIELDS:
            st.session_state[f"{field}_{row}"] = st.session_state.get(
                f"{field}_{row + 1}",
                "" if field == "subject_name" else 0.0,
            )
    for field in SUBJECT_FIELDS:
        st.session_state.pop(f"{field}_{count - 1}", None)
    st.session_state["subject_count"] = count - 1
    clear_calculation()


st.set_page_config(page_title="Grade Calculator", page_icon="🎓", layout="wide")
st.markdown(
    """
    <style>
    .block-container { padding-top: 2rem; padding-bottom: 2rem; }
    [data-testid="stMetric"] {
        background: #f3f6fa;
        border: 1px solid #e1e7ef;
        padding: 0.8rem 1rem;
        border-radius: 0.65rem;
        color: #172b4d;
    }
    [data-testid="stMetric"] label,
    [data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #172b4d;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "subject_count" not in st.session_state:
    st.session_state["subject_count"] = 1
    st.session_state["calculation"] = None

st.title("🎓 Grade Calculator")
st.caption("Calculate subject grades and your credit-weighted SGPA.")

st.subheader("Subject details")
st.caption(
    "Enter subject marks, maximum marks, and credits. All fields are required; "
    "marks and credits must be positive."
)

for index in range(st.session_state["subject_count"]):
    columns = st.columns([2, 1, 1, 1, 0.7])
    columns[0].text_input(
        "Subject name",
        key=f"subject_name_{index}",
        on_change=clear_calculation,
    )
    columns[1].number_input(
        "Marks obtained",
        min_value=0.0,
        value=0.0,
        step=1.0,
        key=f"marks_obtained_{index}",
        on_change=clear_calculation,
    )
    columns[2].number_input(
        "Maximum marks",
        min_value=0.0,
        value=0.0,
        step=1.0,
        key=f"maximum_marks_{index}",
        on_change=clear_calculation,
    )
    columns[3].number_input(
        "Subject credit",
        min_value=0.0,
        value=0.0,
        step=0.5,
        key=f"credit_{index}",
        on_change=clear_calculation,
    )
    columns[4].button(
        "Remove",
        key=f"remove_subject_{index}",
        disabled=st.session_state["subject_count"] == 1,
        on_click=remove_subject,
        args=(index,),
    )

st.button("Add subject", on_click=add_subject)

if st.button("Calculate SGPA", type="primary"):
    subjects = [
        {
            field: st.session_state.get(f"{field}_{index}", "")
            for field in SUBJECT_FIELDS
        }
        for index in range(st.session_state["subject_count"])
    ]
    try:
        st.session_state["calculation"] = calculate_sgpa(
            subjects,
            GRADING_SCALE,
            PASSING_PERCENTAGE,
        )
    except ValueError as error:
        st.session_state["calculation"] = None
        st.error(str(error))

with st.expander("Grading configuration"):
    st.caption(
        "These editable example settings are not official Anna University or "
        "college rules. Update grading_config.py to match your institution."
    )
    st.dataframe(
        [
            {
                "Minimum percentage": minimum,
                "Grade": grade,
                "Grade point": point,
            }
            for minimum, grade, point in GRADING_SCALE
        ],
        width="stretch",
        hide_index=True,
    )
    st.write(f"Passing percentage: {PASSING_PERCENTAGE:g}%")

calculation = st.session_state["calculation"]
if calculation:
    st.divider()
    st.subheader("Overall result")
    metrics = st.columns(6)
    metrics[0].metric("Subjects", calculation["total_subjects"])
    metrics[1].metric("Total credits", f"{calculation['total_credits']:g}")
    metrics[2].metric(
        "Average percentage",
        f"{calculation['overall_average_percentage']:.2f}%",
    )
    metrics[3].metric("SGPA", f"{calculation['sgpa']:.2f}")
    metrics[4].metric("Overall grade", calculation["overall_grade"])
    metrics[5].metric("Result", calculation["result"])
    st.caption(
    "SGPA = Σ (subject credit × subject grade point) / total credits"
    )

    st.subheader("Subject-wise results")
    st.dataframe(
        [
            {
                "Subject": subject["subject_name"],
                "Marks": (
                    f"{subject['marks_obtained']:g} / "
                    f"{subject['maximum_marks']:g}"
                ),
                "Credit": f"{subject['credit']:g}",
                "Percentage": f"{subject['percentage']:.2f}%",
                "Grade": subject["grade"],
                "Grade point": f"{subject['grade_point']:g}",
            }
            for subject in calculation["subjects"]
        ],
        width="stretch",
        hide_index=True,
    )
