import java.util.*;

record Event(int eventId, int priority) implements Comparable<Event> {
    public int compareTo(Event o) {
        if (priority > o.priority)
            return -1;
        else if (priority < o.priority) {
            return 1;
        }
        if (eventId > o.eventId) {
            return 1;
        }
        if (eventId < o.eventId) {
            return -1;
        }
        return 0;
    }
}

class EventManager {
    PriorityQueue<Event> que = new PriorityQueue<>();
    Map<Integer, Integer> events = new HashMap<>();

    public EventManager(int[][] events) {
        int n = events.length;
        for (int i = 0; i < n; i++) {
            que.offer(new Event(events[i][0], events[i][1]));
            this.events.put(events[i][0], events[i][1]);
        }
    }

    public void updatePriority(int eventId, int newPriority) {
        events.put(eventId, newPriority);
        que.offer(new Event(eventId, newPriority));
    }

    public int pollHighest() {
        Event e = null;
        while (que.peek() != null) {
            Event temp = que.poll();
            if (!events.containsKey(temp.eventId())) {
                continue;
            }
            if (temp.priority() == events.get(temp.eventId())) {
                e = temp;
                events.remove(e.eventId());
                break;
            }
        }
        if (e != null) {
            return e.eventId();
        }
        return -1;
    }
}

/**
 * Your EventManager object will be instantiated and called as such:
 * EventManager obj = new EventManager(events);
 * obj.updatePriority(eventId,newPriority);
 * int param_2 = obj.pollHighest();
 */
