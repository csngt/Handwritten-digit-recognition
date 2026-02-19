import tkinter as tk
from PIL import Image, ImageDraw
import numpy as np
from tensorflow.keras.models import load_model

# Load trained model
model = load_model("digit_model.h5")

# Create main window
window = tk.Tk()
window.title("Draw a Digit")

canvas_width = 300
canvas_height = 300

canvas = tk.Canvas(window, width=canvas_width, height=canvas_height, bg="black")
canvas.pack()

# Create PIL image for drawing
image = Image.new("L", (canvas_width, canvas_height), "black")
draw = ImageDraw.Draw(image)

def draw_lines(event):
    x, y = event.x, event.y
    r = 8
    canvas.create_oval(x-r, y-r, x+r, y+r, fill="white", outline="white")
    draw.ellipse([x-r, y-r, x+r, y+r], fill="white")

canvas.bind("<B1-Motion>", draw_lines)

def clear():
    canvas.delete("all")
    draw.rectangle([0, 0, canvas_width, canvas_height], fill="black")

def predict():
    # Resize to 28x28
    img = image.resize((28, 28))
    img_array = np.array(img)
    
    img_array = img_array / 255.0
    img_array = img_array.reshape(1, 28, 28, 1)
    
    prediction = model.predict(img_array)
    digit = np.argmax(prediction)
    
    result_label.config(text=f"Prediction: {digit}")

predict_button = tk.Button(window, text="Predict", command=predict)
predict_button.pack()

clear_button = tk.Button(window, text="Clear", command=clear)
clear_button.pack()

result_label = tk.Label(window, text="Prediction: ", font=("Arial", 20))
result_label.pack()

window.mainloop()