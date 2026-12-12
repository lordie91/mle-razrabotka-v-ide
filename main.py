from src.reporter import DataFrameReporter
import pandas as pd

def main():
    data = pd.read_csv('data/payments.csv')
    reporter = DataFrameReporter()
    reporter.show_report(data, title='Отчет по данным оплат')
if __name__ == '__main__':
    main()