import java.util.*;

record Tweet(int tweetId, int time, int userId) {

}

class Twitter {
    int time = 0;
    Map<Integer, Deque<Tweet>> userTweets = new HashMap<>();
    Map<Integer, Set<Integer>> follow = new HashMap<>();

    public Twitter() {

    }

    public void postTweet(int userId, int tweetId) {
        if (!userTweets.containsKey(userId)) {
            userTweets.put(userId, new ArrayDeque<>());
        }
        var que = userTweets.get(userId);
        if (que.size() == 10) {
            que.pollFirst();
        }
        que.offerLast(new Tweet(tweetId, time, userId));
        time++;
    }

    public List<Integer> getNewsFeed(int userId) {
        var list = new ArrayList<Tweet>();
        Deque<Tweet> cur = userTweets.get(userId);
        if (cur != null) {
            list.addAll(cur);
        }
        var followees = follow.getOrDefault(userId, new HashSet<>());
        for (var followeeId : followees) {
            list.addAll(userTweets.getOrDefault(followeeId, new ArrayDeque<>()));
        }
        Collections.sort(list, Comparator.comparing((Tweet t) -> -t.time()));

        var res = new ArrayList<Integer>();
        for (int i = 0; i < Math.min(10, list.size()); i++) {
            res.add(list.get(i).tweetId());
        }
        return res;
    }

    public void follow(int followerId, int followeeId) {
        if (!follow.containsKey(followerId)) {
            follow.put(followerId, new HashSet<>());
        }
        var st = follow.get(followerId);
        st.add(followeeId);
    }

    public void unfollow(int followerId, int followeeId) {
        if (!follow.containsKey(followerId))
            return;

        var st = follow.get(followerId);
        if (st.contains(followeeId)) {
            st.remove(followeeId);
        }
    }
}

/**
 * Your Twitter object will be instantiated and called as such:
 * Twitter obj = new Twitter();
 * obj.postTweet(userId,tweetId);
 * List<Integer> param_2 = obj.getNewsFeed(userId);
 * obj.follow(followerId,followeeId);
 * obj.unfollow(followerId,followeeId);
 */
