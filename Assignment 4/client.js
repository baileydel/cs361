const zmq = require("zeromq");

async function run() {
  const socket = new zmq.Request();
  socket.connect("tcp://localhost:5555");

  const message = "This is a message from CS361";
  console.log(`Client sending: ${message}`);
  await socket.send(message);

  const [reply] = await socket.receive();
  console.log(`Client received: ${reply.toString()}`);

  socket.close();
}

run();
