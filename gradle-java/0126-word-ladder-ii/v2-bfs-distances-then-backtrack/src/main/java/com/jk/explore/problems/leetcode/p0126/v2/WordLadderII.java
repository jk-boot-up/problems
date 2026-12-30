package com.jk.explore.problems.leetcode.p0126.v2;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.LinkedList;
import java.util.List;

public class WordLadderII {

    public List<List<String>> findLadders(String beginWord, String endWord, List<String> wordList) {
        MyHashSet<String> words = new MyHashSet<>();
        for (String w : wordList) words.add(w);
        List<List<String>> ladders = new ArrayList<>();
        if (!words.contains(endWord)) return ladders;
        words.add(beginWord);
        MyHashMap<String, Integer> dist = new MyHashMap<>();
        dist.put(beginWord, 0);
        Deque<String> queue = new ArrayDeque<>(List.of(beginWord));
        while (!queue.isEmpty() && !dist.containsKey(endWord)) {
            String w = queue.poll();
            for (String next : neighbours(w, words)) if (dist.putIfAbsent(next, dist.get(w) + 1) == null) queue.add(next);
        }
        if (dist.containsKey(endWord)) walkBack(endWord, dist, words, new LinkedList<>(List.of(endWord)), ladders);
        return ladders;
    }

    private void walkBack(String word, MyHashMap<String, Integer> dist, MyHashSet<String> words, LinkedList<String> path, List<List<String>> out) {
        int d = dist.get(word);
        if (d == 0) {
            out.add(new ArrayList<>(path));
            return;
        }
        for (String prev : neighbours(word, words)) {
            if (dist.getOrDefault(prev, -1) != d - 1) continue;
            path.addFirst(prev);
            walkBack(prev, dist, words, path, out);
            path.removeFirst();
        }
    }

    private List<String> neighbours(String word, MyHashSet<String> words) {
        List<String> out = new ArrayList<>();
        char[] c = word.toCharArray();
        for (int i = 0; i < c.length; i++) {
            char old = c[i];
            for (char x = 'a'; x <= 'z'; x++) {
                if (x == old) continue;
                c[i] = x;
                String s = new String(c);
                if (words.contains(s)) out.add(s);
            }
            c[i] = old;
        }
        return out;
    }
}
