# ```python
from apscheduler.schedulers.blocking import BlockingScheduler

from automation.etl_pipeline import run_etl_pipeline


# Create scheduler
scheduler = BlockingScheduler()


# Schedule ETL pipeline every 15 minutes
scheduler.add_job(
    run_etl_pipeline,
    trigger="interval",
    minutes=15,
    id="climate_data_collection",
    max_instances=1,
    coalesce=True,
    misfire_grace_time=900
)


if __name__ == "__main__":

    print("Climate Data Scheduler Started!")

    # Run pipeline immediately
    run_etl_pipeline()

    print("\nNext data collection will happen every 15 minutes.")

    # Keep scheduler running
    scheduler.start()
