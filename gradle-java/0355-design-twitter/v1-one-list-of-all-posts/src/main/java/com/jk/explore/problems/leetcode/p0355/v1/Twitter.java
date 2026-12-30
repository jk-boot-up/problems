package com.jk.explore.problems.leetcode.p0355.v1;

import java.util.ArrayList;
import java.util.List;

public class Twitter {

    private record Post(int user, int id) { }

    private final List<Post> posts = new ArrayList<>();
    private final MyHashMap<Integer, MyHashSet<Integer>> followed = new MyHashMap<>();

    public void postTweet(int userId, int tweetId) {
        posts.add(new Post(userId, tweetId));
    }

    public List<Integer> getNewsFeed(int userId) {
        MyHashSet<Integer> people = followed.getOrDefault(userId, new MyHashSet<>());
        List<Integer> feed = new ArrayList<>();
        for (int i = posts.size() - 1; i >= 0 && feed.size() < 10; i--) {
            Post post = posts.get(i);
            if (post.user() == userId || people.contains(post.user())) feed.add(post.id());
        }
        return feed;
    }

    public void follow(int followerId, int followeeId) {
        followed.computeIfAbsent(followerId, id -> new MyHashSet<>()).add(followeeId);
    }

    public void unfollow(int followerId, int followeeId) {
        if (followed.containsKey(followerId)) followed.get(followerId).remove(followeeId);
    }
}
