import logging

from apscheduler.schedulers.blocking import BlockingScheduler
from collect_keywords_from_gg_trends.task import \
    collect_keywords_from_gg_trends_task

logging.basicConfig(level=logging.INFO)
scheduler = BlockingScheduler()


@scheduler.scheduled_job(name="Collect Keywords from GG Trends Task", trigger='interval', hours=4)
def scheduled_job():
    logging.info("### Running scheduled task: **Collect Keywords from GG Trends** ...")
    collect_keywords_from_gg_trends_task()
    logging.info("### Done task: **Collect Keywords from GG Trends** ...")


if __name__ == "__main__":
    # Run first time for task
    logging.info("### Running initial execution of task: **Collect Keywords from GG Trends** ...")
    collect_keywords_from_gg_trends_task()


    scheduler.start()
    logging.info("Started scheduler...")
