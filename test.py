import google.generativeai as genai
import os

genai.configure(api_key="AIzaSyBiGvg7UA8pa8O3oIFL-7Xd2oSsi97ZBmk")
for m in genai.list_models():
    print(m.name)



