import pandas as pd
from bokeh.plotting import figure, output_file, save
from bokeh.models import ColumnDataSource, HoverTool

# Create dataset
df = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"],
    "sales": [120, 135, 128, 150, 165, 158, 180, 192]
})

# Prepare data
source = ColumnDataSource(df)

# Save chart as HTML
output_file("sales.html")

# Create interactive chart
p = figure(
    x_range=df["month"].tolist(),
    title="Monthly Sales",
    x_axis_label="Month",
    y_axis_label="Sales",
    tools="pan,wheel_zoom,box_zoom,reset"
)

# Draw line and points
p.line("month", "sales", source=source, line_width=2)
p.scatter("month", "sales", source=source, size=10)

# Add hover information
hover = HoverTool(
    tooltips=[("Month", "@month"), ("Sales", "@sales")]
)
p.add_tools(hover)

# Save chart
save(p)

print("Interactive chart saved as sales.html")
