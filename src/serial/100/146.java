import java.util.*;

record Item(int key, int time) {}
class LRUCache {
    private final Map<Integer, Integer> kv = new HashMap<>();
    private final Map<Integer, Integer> kTime = new HashMap<>();
    private final Deque<Item> que = new ArrayDeque<>();

    private final int capacity;
    private int time = 0;
    public LRUCache(int capacity) {
        this.capacity = capacity;
    }
    
    public int get(int key) {
        if(kv.containsKey(key)) {
            var val = kv.get(key);
            kTime.put(key, time);
            que.offerLast(new Item(key, time));
            time++;
            return val;
        }
        return -1;
    }
    
    public void put(int key, int value) {
        if(kv.containsKey(key)) {
            kv.put(key, value);
            kTime.put(key, time);
            que.offerLast(new Item(key, time));
            time++;
            return;
        }
        while(kv.size() == capacity) {
            var item = que.pollFirst();
            // System.out.println(item);
            if(kTime.get(item.key()) == item.time()) {
                kv.remove(item.key());
            }
        }
        kv.put(key, value);
        kTime.put(key, time);
        que.offerLast(new Item(key, time));
        time++;
    }
}

/**
 * Your LRUCache object will be instantiated and called as such:
 * LRUCache obj = new LRUCache(capacity);
 * int param_1 = obj.get(key);
 * obj.put(key,value);
 */
