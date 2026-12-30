package com.jk.explore.problems.leetcode.p0139.v1;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.List;

public class WordBreak {

    public boolean wordBreak(String s, List<String> wordDict) {
        boolean[] seen = new boolean[s.length() + 1];
        Deque<Integer> queue = new ArrayDeque<>(List.of(0));
        while (!queue.isEmpty()) {
            int from = queue.poll();
            for (String word : wordDict) {
                int to = from + word.length();
                if (!s.startsWith(word, from) || seen[to]) continue;
                if (to == s.length()) return true;
                seen[to] = true;
                queue.add(to);
            }
        }
        return false;
    }
}
