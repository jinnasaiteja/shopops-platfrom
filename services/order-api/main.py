from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pika
import json
import os
import time

app = FastAPI(title="order-api")

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
QUEUE_NAME = "order_queue"


class Order(BaseModel):
    product_id: int
    quantity: int
    customer_name: str


def get_rabbitmq_connection(retries: int = 10, delay: int = 3):
    last_error = None

    for attempt in range(1, retries + 1):
        try:
            print(f"[order-api] Connecting to RabbitMQ host={RABBITMQ_HOST}, attempt={attempt}")
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(host=RABBITMQ_HOST)
            )
            print("[order-api] Connected to RabbitMQ successfully")
            return connection
        except Exception as e:
            last_error = e
            print(f"[order-api] RabbitMQ connection failed on attempt {attempt}: {e}")
            time.sleep(delay)

    raise last_error


def publish_order(order_data: dict):
    connection = None
    try:
        connection = get_rabbitmq_connection()
        channel = connection.channel()
        channel.queue_declare(queue=QUEUE_NAME, durable=True)

        channel.basic_publish(
            exchange="",
            routing_key=QUEUE_NAME,
            body=json.dumps(order_data),
            properties=pika.BasicProperties(delivery_mode=2),
        )
        print(f"[order-api] Published order to queue: {order_data}")

    finally:
        if connection and connection.is_open:
            connection.close()


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "order-api",
        "rabbitmq_host": RABBITMQ_HOST
    }


@app.post("/orders")
def create_order(order: Order):
    order_data = order.dict()

    try:
        publish_order(order_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to publish order: {str(e)}")

    return {
        "message": "Order received and queued successfully",
        "service": "order-api",
        "order": order_data
    }