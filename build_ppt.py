from pptx import Presentation
from pptx.util import Inches, Pt
import os

prs = Presentation('1776311194-1776165716-1730262489-1729507042-DIY Project ppt template - Copy.pptx')

# Helper function to replace text in a specific shape
def replace_text(slide, shape_name_substring, new_text):
    for shape in slide.shapes:
        if not shape.has_text_frame:
            continue
        if shape_name_substring.lower() in shape.name.lower() or shape_name_substring.lower() in shape.text.lower():
            shape.text = new_text

# Slide 0: Title Slide
slide_0 = prs.slides[0]
for shape in slide_0.shapes:
    if shape.has_text_frame:
        if 'Title' in shape.name:
            shape.text = 'Car Market Trends Analysis'
        elif 'Student Name' in shape.text:
            shape.text = 'Intern, Vois Tech'
            
# Slide 1: Problem Statement
slide_1 = prs.slides[1]
for shape in slide_1.shapes:
    if shape.has_text_frame and shape.name.startswith('Text Placeholder'):
        shape.text = "The second-hand vehicle market is rapidly growing, but pricing a used car involves multiple complex factors. Our goal is to analyze historical car sales data to uncover market trends, identify which vehicle models are most popular, understand the impact of depreciation across different brands, and determine how factors like manufacturing year and kilometers driven affect final selling prices."

# Slide 2: Project Description
slide_2 = prs.slides[2]
for shape in slide_2.shapes:
    if shape.has_text_frame and 'Project Description' in shape.text:
        shape.text = "Project Description:\n\nWe analyzed a dataset of 301 used vehicles containing 98 unique models, with manufacturing years spanning from 2003 to 2018.\n\nKey Activities:\n1. Data Cleaning & Preprocessing (Separating Two-Wheelers and Cars)\n2. Exploratory Data Analysis (EDA) on Pricing and Depreciation\n3. Answering 25 specific business questions regarding deals, highest/lowest prices, and user trends.\n4. Visualizing correlations using Matplotlib."

# Slide 3: End Users
slide_3 = prs.slides[3]
for shape in slide_3.shapes:
    if shape.has_text_frame and shape.name.startswith('Text Placeholder'):
        shape.text = "1. Used Car Dealerships (for pricing intelligence)\n2. Individual Sellers (to estimate their car's value)\n3. Second-hand Car Buyers (to identify undervalued deals)\n4. Market Researchers & Analysts"

# Slide 4: Technology Used
slide_4 = prs.slides[4]
for shape in slide_4.shapes:
    if shape.has_text_frame and shape.name.startswith('Text Placeholder'):
        shape.text = "- Python 3\n- Pandas (Data manipulation and aggregation)\n- NumPy (Numerical operations)\n- Matplotlib / Seaborn (Data visualization)\n- Jupyter Notebook (Interactive code execution and reporting)"

# Slide 5: Results & Screenshots
slide_5 = prs.slides[5]
for shape in slide_5.shapes:
    if shape.has_text_frame:
        if 'RESULTS' in shape.text:
            shape.text = "RESULTS & VISUALIZATIONS"
        elif 'Add screen shots' in shape.text:
            shape.text = "Here are the insights and visualizations generated from the Python code:"

# Add images to Slide 5
try:
    pic1 = slide_5.shapes.add_picture('top_10_sold.png', Inches(0.5), Inches(2.0), width=Inches(4.0))
    pic2 = slide_5.shapes.add_picture('fuel_type_distribution.png', Inches(5.0), Inches(2.0), width=Inches(3.5))
except Exception as e:
    print("Error adding images to slide 5:", e)

# Let's duplicate the Results slide to show the other two charts!
# Wait, python-pptx cannot easily duplicate slides, so we will just add a new slide with a blank layout or title/content layout
blank_slide_layout = prs.slide_layouts[5] # Usually blank or title only
slide_6 = prs.slides.add_slide(blank_slide_layout)
title = slide_6.shapes.title
if title:
    title.text = "More Visualizations: Depreciation & Pricing"

try:
    pic3 = slide_6.shapes.add_picture('depreciation_by_brand.png', Inches(0.5), Inches(1.5), width=Inches(4.5))
    pic4 = slide_6.shapes.add_picture('price_vs_year.png', Inches(5.5), Inches(1.5), width=Inches(4.0))
except Exception as e:
    print("Error adding images to slide 6:", e)

# The thank you slide is now slide 7 (originally 6)
# It's already fine.

# Save the updated presentation
output_path = 'Car_Market_Trends_Presentation.pptx'
prs.save(output_path)
print(f'Successfully created {output_path}')
