# app.py -- YOUR TASK
# ============================================================
#  InterviewIQ -- Gradio interface
#  Wrap your agent in a browser UI: step through
#  interview_bank.py's questions, show feedback per answer,
#  show a running scorecard, let the user ask the coach a
#  free-form meta-question ("how am I doing?"), and show a
#  final report on request.
#
#  The gr.Blocks layout below is given -- your job is the
#  three handler functions it wires up. Reuse agent.py's
#  run_turn / ask_agent / ask_for_final_report; don't
#  re-implement any agent logic here.
#
#  Run:  python app.py
# ============================================================

import gradio as gr
from interview_bank import QUESTIONS
import agent


def format_scorecard():
    """Render agent.session_log as a short Markdown summary (one line per
    question answered so far, e.g. relevance score + filler count)."""
    pass


def on_submit(answer, q_index):
    """Score `answer` against QUESTIONS[q_index] via agent.run_turn, then
    return: (feedback_text, scorecard_markdown, next_q_index,
    next_question_display_text, "" [to clear the answer box]).
    Handle the case where q_index is already past the last question."""
    pass


def ask_coach(message):
    """Send a free-form question to agent.ask_agent and return its reply."""
    pass


def final_report():
    """Return agent.ask_for_final_report()."""
    pass


with gr.Blocks(title="InterviewIQ") as demo:
    gr.Markdown("## InterviewIQ -- AI Mock Interview Coach")

    q_index_state = gr.State(0)
    question_display = gr.Markdown(f"**Q1.** {QUESTIONS[0]['question']}")
    answer_box = gr.Textbox(label="Your answer", lines=4)
    submit_btn = gr.Button("Submit Answer")
    feedback_box = gr.Markdown(label="Coach feedback")

    gr.Markdown("### Scorecard")
    scorecard_box = gr.Markdown("_No answers scored yet._")

    gr.Markdown("### Ask the coach (memory check)")
    meta_box = gr.Textbox(label='e.g. "How am I doing so far?" or "What is my weakest area?"')
    meta_btn = gr.Button("Ask")
    meta_reply = gr.Markdown()

    report_btn = gr.Button("Get Final Report")
    report_box = gr.Markdown()

    submit_btn.click(
        on_submit,
        inputs=[answer_box, q_index_state],
        outputs=[feedback_box, scorecard_box, q_index_state, question_display, answer_box],
    )
    meta_btn.click(ask_coach, inputs=meta_box, outputs=meta_reply)
    report_btn.click(final_report, outputs=report_box)

if __name__ == "__main__":
    demo.launch()
