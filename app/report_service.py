import pandas as pd

class ReportService:

    def export_csv(self, df):

        file_name = "outputs/reports/export.csv"

        df.to_csv(
            file_name,
            index=False
        )

        return file_name