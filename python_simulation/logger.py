import random
import csv
import time
from datetime import datetime

while True:

    temp = random.randint(20,40)
    hum = random.randint(40,90)
    soil = random.randint(500,3000)

    with open(
        "farm_log.csv",
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            datetime.now(),
            temp,
            hum,
            soil
        ])

    print(
        temp,
        hum,
        soil
    )

    time.sleep(5)