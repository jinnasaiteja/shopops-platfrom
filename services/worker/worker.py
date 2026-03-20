import pika
import json
import time
import os

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")
QUEUE_NAME = "order_queue"


def process_order(ch, method, properties, body):
    try:
        order = json.loads(body)
        print(f"[worker] Received order: {order}")
        print(
            f"[worker] Processing order for {order['customer_name']} "
            f"(product_id={order['product_id']}, quantity={order['quantity']})"
        )
        time.sleep(5)
        print("[worker] Order processed successfully")
        ch.basic_ack(delivery_tag=method.delivery_tag)
    except Exception as e:
        print(f"[worker] Error processing order: {e}")


def start_worker():
    print(f"[worker] Starting worker with RABBITMQ_HOST={RABBITMQ_HOST}")

    while True:
        try:
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(host=RABBITMQ_HOST)
            )
            channel = connection.channel()

            channel.queue_declare(queue=QUEUE_NAME, durable=True)
            channel.basic_qos(prefetch_count=1)
            channel.basic_consume(queue=QUEUE_NAME, on_message_callback=process_order)

            print("[worker] Waiting for orders...", flush=True)
            channel.start_consuming()

        except KeyboardInterrupt:
            print("\n[worker] Worker stopped manually.")
            break
        except Exception as e:
            print(f"[worker] RabbitMQ connection failed: {e}")
            print("[worker] Retrying in 5 seconds...")
            time.sleep(5)


if __name__ == "__main__":
    start_worker()