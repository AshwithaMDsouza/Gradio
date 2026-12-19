import gradio as gr
gr.close_all()

def getDetails(name, age, preference, ,profile_pic):
  return profile_pic, f" Name:{name}\n Age:{age}\n Subject Preference:{preference}\n Hobbies:{[h for h in hobbies]}"

demo = gr.Interface(
    fn=getDetails,
    inputs = [gr.Textbox(label="Name: "),
        gr.Slider(label="Age: "),
        gr.Radio(label="Subject Preference: ", choices=['C','C#','Python']),
        gr.Checkboxgroup(label='Hobbies:', choices=['Painting','Singing','Reading','Gaming'])
        gr.Image(label='Profile Pic'),
    ]
    outputs=[gr.Image,gr.Textbox()],
)
demo.launch()


