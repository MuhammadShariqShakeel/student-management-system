
import time
import asyncio
from concurrent.futures import ThreadPoolExecutor
from grade_calculator import calculate_grade


def save_student(record):
    time.sleep(2)
    return f"Student {record['name']} saved successfully"


def calculate_student_grade(record):
    time.sleep(2)
    grade = calculate_grade(record["mark"])
    return f"Grade calculated: {grade}"


def prepare_report(record):
    time.sleep(2)
    return f"Report prepared for {record['name']}"


def send_notification(record):
    time.sleep(2)
    return f"Notification sent to {record['name']}"


async def async_save_student(record):
    await asyncio.sleep(2)
    return f"Student {record['name']} saved successfully"


async def async_calculate_grade(record):
    await asyncio.sleep(2)
    grade = calculate_grade(record["mark"])
    return f"Grade calculated: {grade}"


async def async_prepare_report(record):
    await asyncio.sleep(2)
    return f"Report prepared for {record['name']}"


async def async_send_notification(record):
    await asyncio.sleep(2)
    return f"Notification sent to {record['name']}"


def run_async_jobs(record):
    async def execute():
        return await asyncio.gather(
            async_save_student(record),
            async_calculate_grade(record),
            async_prepare_report(record),
            async_send_notification(record)
        )

    return asyncio.run(execute())


def run_processing(mode):
    record = {
        "id": 999,
        "name": "Sample Student",
        "mark": 85
    }

    start_time = time.perf_counter()

    if mode == "sequential":
        results = [
            save_student(record),
            calculate_student_grade(record),
            prepare_report(record),
            send_notification(record)
        ]

    elif mode == "threaded":
        with ThreadPoolExecutor(max_workers=4) as executor:
            jobs = [
                save_student,
                calculate_student_grade,
                prepare_report,
                send_notification
            ]
            results = list(executor.map(lambda job: job(record), jobs))

    elif mode == "asyncio":
        results = run_async_jobs(record)

    else:
        raise ValueError("Invalid mode. Use sequential, threaded, or asyncio")

    elapsed_time = round(time.perf_counter() - start_time, 3)

    return {
        "mode": mode,
        "elapsed_seconds": elapsed_time,
        "results": results
    }

