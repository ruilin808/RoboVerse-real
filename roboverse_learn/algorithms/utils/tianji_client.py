import zmq
import json


class TianjiClient:
    def __init__(self, server_ip="192.168.50.253", port=1234):
        context = zmq.Context()
        self.socket = context.socket(zmq.REQ)
        self.socket.connect(f"tcp://{server_ip}:{port}")

    def call(self, method, *args, **kwargs):
        msg = {
            "method": method,
            "args": args,
            "kwargs": kwargs
        }
        self.socket.send_string(json.dumps(msg))
        reply = json.loads(self.socket.recv_string())

        if reply["status"] == "error":
            raise RuntimeError(reply["message"])

        return reply.get("result")

    # —— 对外接口，和本地 Robot 一模一样 ——
    def goto(self, q, arm="A"):
        return self.call("goto", q, arm=arm)

    def rotate(self, arm="A"):
        return self.call("rotate", arm=arm)

    def home(self, arm="A"):
        return self.call("home", arm=arm)
