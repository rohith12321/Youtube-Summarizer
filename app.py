import gradio as gr
from transcript import extract_video_id, get_transcript
from text_summarizer import summarize_video

def process_video(url, detailed):
    try:
        video_id = extract_video_id(url)
        text = get_transcript(video_id)
        summary = summarize_video(text, detailed=detailed)
        return summary
    except Exception as e:
        raise gr.Error(str(e))

demo = gr.Interface(
    fn=process_video,
    inputs=[
        gr.Textbox(
            label="YouTube URL",
            placeholder="Paste your YouTube video link here..."
        ),
        gr.Checkbox(
            label="Detailed Summary",
            value=True
        )
    ],
    outputs=gr.Textbox(
        label="Generated Summary",
        lines=15
    ),
    title="YouTube Video Summarizer",
    description="Generate concise or detailed summaries of YouTube videos using DistilBART."
)

if __name__ == "__main__":
    demo.launch(share = True)