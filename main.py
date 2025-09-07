# import pika
# from fastapi import FastAPI
# app=FastAPI()
# #connection RobbitMQ
# connection=pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
# channel = connection.channel()
# channel.queue_declare(queue="task_queue", durable=True)
#
# @app.post("/send_task/{task}")
# async def send_task(task:str):
#     channel.basic_publish(
#         exchange="",
#         body=task,
#         properties=pika.BasicProperties(
#             delivery_mode=2
#         )
#     )
#     return {"status":"Task sent"}
#
# connection.close()
#
#
# def callback(ch, method, properties, body):
#     print(f"Received task: {body.decode()}")
#
#
# def start_consumer():
#     channel.basic_consume(queue="task_queue", on_message_callback=callback,
#                           auto_ack=True)
#     print("waiting for messages. To exit press CTRL +C")
#     channel.start_consuming()
# start_consumer()
# # connection.close()