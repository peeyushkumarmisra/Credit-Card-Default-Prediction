import os
import pandas as pd
from pymongo.mongo_client import MongoClient

uri = os.environ['MONGODB_URI']  # set this in your shell; never commit credentials
client = MongoClient(uri)
database = 'creditcard_data'
collection = 'creditcard'
df = pd.read_csv(os.path.join('notebook', 'ccFraud.csv'))
ds = df.to_dict(orient='records')
client[database][collection].insert_many(ds)
