import os

from azure.servicebus import ServiceBusClient, ServiceBusMessage

CONNECTION_STR = os.environ["SERVICEBUS_CONNECTION_STRING"]
TOPIC_NAME = "orden-creada"

def enviar_mensaje():
    with ServiceBusClient.from_connection_string(CONNECTION_STR) as client:
        with client.get_topic_sender(topic_name=TOPIC_NAME) as sender:
            mensaje = ServiceBusMessage("Orden #123 creada - MontoTotal: 150")
            sender.send_messages(mensaje)
            print(f"Mensaje enviado al tópico '{TOPIC_NAME}'")

if __name__ == "__main__":
    enviar_mensaje()
