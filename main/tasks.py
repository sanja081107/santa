from celery import shared_task
import pandas as pd

from main.models import *


@shared_task
def upload_file_task(json_data):

    df = pd.read_json(json_data, orient='split')
    print(df.head())

    df = df.where(pd.notnull(df), None)
    objects_to_create = []
    for index, row in df.iterrows():
        obj = Codes(
            code=row['id'],
            city=row['city'],
            short_name=row['short_name'],
            full_name=row['full_name']
        )
        objects_to_create.append(obj)
    Codes.objects.bulk_create(objects_to_create, batch_size=10000)
    return print('Данные успешно загружены!!!!')
