# Course Schedule

Represent each prerequisite as a directed edge from prerequisite to course. Kahn's topological-sort algorithm repeatedly removes courses with zero incoming edges. If all courses are processed, the graph has no cycle and the schedule is possible.

Run:
```bash
python dsa/course_schedule.py
python -m unittest dsa.test_course_schedule -v
```

Time: O(V + E). Space: O(V + E) for adjacency lists and indegrees.
