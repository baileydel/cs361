# CS361: Software Engineering I

My assignments from CS361 at Oregon State University. The course project is an assignment planner for students, built over several sprints along with microservices shared between teammates.

## Folders

| Folder | What's in it |
| --- | --- |
| `Assignment 1` | A Tkinter image viewer that talks to two small services through text files. `PRNGService.py` writes a pseudo-random number when it sees `run` in `prng-service.txt`. `ImageService.py` turns that number into the path of a picture in `images/`. `main.py` is the window that asks for a new image and shows it. |
| `Assignment 2` | The project plan (PDF): environment setup, product goal, user stories, quality attributes and the Sprint 1 plan for the assignment planner. |
| `Assignment 3` | A copy of the Assignment 2 plan. The Sprint 1 UI design slides for this assignment are in `Assignment 5`. |
| `Assignment 4` | A case study on how NVIDIA NIM uses microservices (Word and PDF), a small ZeroMQ request and reply example with a Node client (`client.js`) and a Python server (`server.py`), and my team's diagram of who builds which program and microservice. |
| `Assignment 5` | The Sprint 1 UI design slides: sitemap, wireframes, a paper prototype and the inclusivity heuristics write-up. |

## Running the code

Assignment 1 needs three terminals, all started from `Assignment 1/src`:

```
python PRNGService.py
python ImageService.py
python main.py
```

Assignment 4 needs `pip install pyzmq` and `npm install`. Start `python server.py`, then run `node client.js`.

## Related repos

The course project itself lives in separate repos:

- [duely](https://github.com/baileydel/duely): the assignment planner
- [Priority-Sorting-Microservice](https://github.com/baileydel/Priority-Sorting-Microservice): the priority sorting microservice
