from app.celery_app import celery_app
import os

from app.services.write_csv import write_csv

@celery_app.task(bind=True)
def generate_report_task(self, title: str, data: list):
    try:
        os.makedirs('reports', exist_ok=True)

        filename = f'reports/{self.request.id}.csv'

        # write csv
        write_csv(filename, data)
        print('finished successfully')
        return {'file_path': filename, 'title': title}
    
    except Exception as e:
        print(f'task failed {e}')