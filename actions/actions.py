from rasa_sdk import Action
from rasa_sdk.executor import CollectingDispatcher
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("database/data.csv")

class ActionGetSales(Action):
    def name(self):
        return "action_get_sales"

    def run(self, dispatcher, tracker, domain):

        total_sales = df["sales"].sum()

        # Create chart
        plt.figure()
        df["sales"].plot(kind="bar")
        plt.title("Sales Chart")
        plt.savefig("sales_chart.png")

        dispatcher.utter_message(text=f"Total Sales: {total_sales}")
        dispatcher.utter_message(text="Sales chart saved as sales_chart.png")

        return []


class ActionGetChurn(Action):
    def name(self):
        return "action_get_churn"

    def run(self, dispatcher, tracker, domain):

        churn_rate = df["churn"].mean()

        dispatcher.utter_message(text=f"Average Churn Rate: {churn_rate}")

        return []