## import the libraries

import os 
import torch 
os.environ['KERAS_BACKEND'] = 'torch'

import keras 
import tensorflow as tf 
import numpy as np
from matplotlib import pyplot as plt
import gradio as gr 

from main import CompletePipeline 

## run the training pipeline ##
pipeline = CompletePipeline()

# start the pipeline # 
pipeline.start_pipeline()
    

## load the final model ## 
final_model = keras.models.load_model(
    "artifacts/model_evaluation/final_model/final_model.keras"
)

## load the classes artifact ## 
classes = np.load("artifacts/data_transformation/classes/classes.npy")



## FUNCTION FOR GRADIO ### 
def image_prediction(image_array):

    res_img = tf.image.resize(image_array, (224, 224))

    pred_img = tf.expand_dims(res_img, axis=0)

    pred = final_model.predict([pred_img])

    idx = tf.argmax(pred, axis=1)

    gem = classes[idx][0]

    return gem




### GRADIO APP ###
# 1. Define a gemstone-inspired theme using emerald and purple hues
gem_theme = gr.themes.Soft(
    primary_hue="emerald",      # Represents gems like Emerald/Jade
    secondary_hue="purple",     # Represents gems like Amethyst
    neutral_hue="slate",
    font=[gr.themes.GoogleFont("Quicksand"), "sans-serif"]
).set(
    button_primary_background_fill="*primary_500",
    button_primary_background_fill_hover="*primary_600",
    button_primary_text_color="white",
    block_title_text_color="*secondary_600",
    block_border_color="*primary_200"
)

# 2. Use gr.Blocks for precise top-to-bottom layout control
with gr.Blocks(theme=gem_theme, title="Image Predictor") as interface:
    gr.Markdown("<h1 style='text-align: center;'>💎 Gemstone Image Predictor 💎</h1>")
    gr.Markdown("<p style='text-align: center;'>Upload an image to predict the gem.</p>")
    
    # gr.Column forces elements to stack vertically
    with gr.Column():
        # Top: Image uploader
        image_input = gr.Image(type="numpy", label="Upload Gem Image")
        
        # Middle: Action button
        predict_btn = gr.Button("Identify Gemstone", variant="primary")
        
        # Bottom: Prediction textbox
        prediction_output = gr.Textbox(label="Prediction Result")

    # 3. Bind the button click to your prediction function
    predict_btn.click(
        fn=image_prediction,
        inputs=image_input,
        outputs=prediction_output
    )

if __name__ == "__main__":
    interface.launch(favicon_path="gem.ico",
    inbrowser=True,
    server_port=7100,
    footer_links=None)