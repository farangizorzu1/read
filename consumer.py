import pika
connection=pika.BlockingConnection(pika.ConnectionParameters(host="localhost"))
channel=connection.channel()
channel.queue_declare(queue="task_queue", durable=True)

def callback(ch, metohd, properties, body):
    print(f"[x] Received task : {body.decode()}" )


channel.basic_consume(
    queue="task_queue",
    on_message_callback=callback ,
    auto_ack=True
)
print(" [*] Waiting for messages. To exit press CTRL+C")
channel.start_consuming()