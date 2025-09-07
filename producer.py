import pika
from fastapi import FastAPI

app = FastAPI(
    title="Farangiz Fastapi"
)

# RabbitMQ ulanishi
connection = pika.BlockingConnection(pika.ConnectionParameters(host="localhost"))
channel = connection.channel()
channel.queue_declare(queue="task_queue", durable=True)

@app.post("/send_task/{task}")
async def send_task(task: str):
    """
    # RabbitMQ

    """
    channel.basic_publish(
        exchange="",
        routing_key="task_queue",  # bu muhim
        body=task,
        properties=pika.BasicProperties(
            delivery_mode=2  # xabarni diskka yozadi (persistent)
        )
    )
    return {"status": "Task sent"}
