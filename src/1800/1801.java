import java.util.*;
record Item(long price, long amount) {

}
class Solution {
    public int getNumberOfBacklogOrders(int[][] orders) {
        int n = orders.length;
        long MOD = 1000000000 + 7;
        PriorityQueue<Item> buy = new PriorityQueue(Comparator.comparing((Item i) -> -i.price()));
        PriorityQueue<Item> sell = new PriorityQueue(Comparator.comparing((Item i) -> i.price()));

        for(int i = 0;i<n;i++) {
            if(orders[i][2] == 0) {
                while(orders[i][1] > 0 && sell.size() > 0 && sell.peek().price() <= orders[i][0]) {
                    var item = sell.poll();
                    long trans = Math.min(item.amount(), orders[i][1]);
                    orders[i][1] -= trans;
                    if(item.amount() > trans) {
                        sell.offer(new Item(item.price(), item.amount() - trans));
                    }
                }
                if(orders[i][1] > 0) {
                    buy.offer(new Item(orders[i][0], orders[i][1]));
                }
            } else {
                while(orders[i][1] > 0 && buy.size() > 0 && buy.peek().price() >= orders[i][0]) {
                    var item = buy.poll();
                    long trans = Math.min(orders[i][1], item.amount());
                    orders[i][1] -= trans;
                    if(item.amount() > trans) {
                        buy.offer(new Item(item.price(), item.amount() - trans));
                    }
                }
                if(orders[i][1] > 0) {
                    sell.offer(new Item(orders[i][0], orders[i][1]));
                }
            }
        }
        long res = 0;
        while(buy.size() >0) {
            var item = buy.poll();
            res += item.amount();
            res %= MOD;
        }
        while(sell.size() >0) {
            var item = sell.poll();
            res += item.amount();
            res %= MOD;
        }

        return (int) res;
    }
}
