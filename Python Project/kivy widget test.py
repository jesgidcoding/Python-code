import os
os.environ["KIVY_GL_BACKEND"] = "angle_sdl2"

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.tabbedpanel import TabbedPanel
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.garden.matplotlib import FigureCanvasKivyAgg
import matplotlib.pyplot as plt
import numpy as np
from collections import Counter


class StatsApp(TabbedPanel):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.do_default_tab = False
        self.ungrouped_tab()
        self.grouped_tab()
        self.graph_tab()

    def ungrouped_tab(self):
        layout = BoxLayout(orientation='vertical')
        self.ungrouped_input = TextInput(hint_text="Enter numbers separated by commas", multiline=False)
        self.ungrouped_result = Label(text="Result:")
        btn_calc = Button(text="Calculate Stats")
        btn_calc.bind(on_press=self.calculate_ungrouped_stats)

        layout.add_widget(self.ungrouped_input)
        layout.add_widget(btn_calc)
        layout.add_widget(self.ungrouped_result)
        self.add_widget(layout)
        layout.text = "Ungrouped"

    def grouped_tab(self):
        layout = BoxLayout(orientation='vertical')
        self.grouped_input = TextInput(hint_text="Enter class data (e.g. 10-20:3, 21-30:5)", multiline=False)
        self.grouped_result = Label(text="Result:")
        btn_calc = Button(text="Calculate Grouped Stats")
        btn_calc.bind(on_press=self.calculate_grouped_stats)

        layout.add_widget(self.grouped_input)
        layout.add_widget(btn_calc)
        layout.add_widget(self.grouped_result)
        self.add_widget(layout)
        layout.text = "Grouped"

    def graph_tab(self):
        layout = BoxLayout(orientation='vertical')
        self.graph_input = TextInput(hint_text="Enter ungrouped or grouped data", multiline=False)
        btn_plot = Button(text="Plot Graph")
        btn_plot.bind(on_press=self.plot_graph)
        self.graph_box = BoxLayout()

        layout.add_widget(self.graph_input)
        layout.add_widget(btn_plot)
        layout.add_widget(self.graph_box)
        self.add_widget(layout)
        layout.text = "Graph"

    def calculate_ungrouped_stats(self, instance):
        try:
            data = list(map(float, self.ungrouped_input.text.split(',')))
            mean = np.mean(data)
            median = np.median(data)
            mode = Counter(data).most_common(1)[0][0]
            var = np.var(data)
            std = np.std(data)

            self.ungrouped_result.text = f"Mean: {mean:.2f}, Median: {median}, Mode: {mode}, Variance: {var:.2f}, Std Dev: {std:.2f}"
        except Exception as e:
            self.ungrouped_result.text = f"Error: {str(e)}"

    def calculate_grouped_stats(self, instance):
        try:
            raw_input = self.grouped_input.text
            pairs = raw_input.split(',')

            class_marks = []
            freqs = []
            for pair in pairs:
                interval, freq = pair.strip().split(':')
                low, high = map(float, interval.strip().split('-'))
                mark = (low + high) / 2
                class_marks.append(mark)
                freqs.append(float(freq))

            total_freq = sum(freqs)
            mean = sum(m * f for m, f in zip(class_marks, freqs)) / total_freq

            self.grouped_result.text = f"Grouped Mean: {mean:.2f}, Total Frequency: {total_freq}"
        except Exception as e:
            self.grouped_result.text = f"Error: {str(e)}"

    def plot_graph(self, instance):
        self.graph_box.clear_widgets()
        try:
            input_text = self.graph_input.text
            if ':' in input_text:
                # Grouped data
                pairs = input_text.split(',')
                labels = []
                values = []
                for pair in pairs:
                    interval, freq = pair.strip().split(':')
                    labels.append(interval.strip())
                    values.append(float(freq))
                fig, ax = plt.subplots()
                ax.bar(labels, values)
                ax.set_title("Grouped Data - Bar Chart")
                ax.set_ylabel("Frequency")
                self.graph_box.add_widget(FigureCanvasKivyAgg(fig))
            else:
                # Ungrouped data
                data = list(map(float, input_text.split(',')))
                fig, ax = plt.subplots()
                ax.hist(data, bins='auto', edgecolor='black')
                ax.set_title("Ungrouped Data - Histogram")
                ax.set_xlabel("Value")
                ax.set_ylabel("Frequency")
                self.graph_box.add_widget(FigureCanvasKivyAgg(fig))
        except Exception as e:
            self.graph_box.add_widget(Label(text=f"Graphing Error: {str(e)}"))


class StatisticsApp(App):
    def build(self):
        return StatsApp()


if __name__ == '__main__':
    StatisticsApp().run()
