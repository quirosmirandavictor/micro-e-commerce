import os

from azure.servicebus import ServiceBusClient

CONNECTION_STR = os.environ["SERVICEBUS_CONNECTION_STRING"]
TOPIC_NAME = "orden-creada"
SUBSCRIPTION_NAME = "notificaciones-sub"  # Change to "inventario-sub" to test the other subscription

def recibir_mensajes():
    with ServiceBusClient.from_connection_string(CONNECTION_STR) as client:
        with client.get_subscription_receiver(
            topic_name=TOPIC_NAME,
            subscription_name=SUBSCRIPTION_NAME,
            max_wait_time=5
        ) as receiver:
            mensajes = receiver.receive_messages(max_message_count=10, max_wait_time=5)
            if not mensajes:
                print(f"No hay mensajes en '{SUBSCRIPTION_NAME}'")
            for msg in mensajes:
                print(f"[{SUBSCRIPTION_NAME}] Recibido: {str(msg)}")
                receiver.complete_message(msg)

if __name__ == "__main__":
    recibir_mensajes()
