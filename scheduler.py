import schedule
import time
from aggregator import PetroyuanAggregator

def job_aggregate():
    try:
        agg = PetroyuanAggregator()
        agg.run()
    except Exception as e:
        print(f"Aggregation error: {e}")

schedule.every(2).hours.do(job_aggregate)

print("PetroYuan Worker started")
print("Aggregation: every 2 hours")

while True:
    schedule.run_pending()
    time.sleep(60)