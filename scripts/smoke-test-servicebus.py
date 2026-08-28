import os

from azure.servicebus import ServiceBusClient, ServiceBusMessage

CONNECTION_STR = os.environ["SERVICEBUS_CONNECTION_STRING"]
QUEUE_NAME = "test-queue"

with ServiceBusClient.from_connection_string(CONNECTION_STR) as client:
    with client.get_queue_sender(QUEUE_NAME) as sender:
        sender.send_messages(ServiceBusMessage("mensaje de prueba"))
    print("Mensaje enviado")

    with client.get_queue_receiver(QUEUE_NAME, max_wait_time=5) as receiver:
        for msg in receiver:
            print("Recibido:", str(msg))
            receiver.complete_message(msg)
