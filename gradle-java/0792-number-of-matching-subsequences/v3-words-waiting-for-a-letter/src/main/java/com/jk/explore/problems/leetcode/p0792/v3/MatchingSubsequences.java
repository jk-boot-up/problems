package com.jk.explore.problems.leetcode.p0792.v3;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Deque;
import java.util.List;

public class MatchingSubsequences {

    public int numMatchingSubseq(String s, String[] words) {
        List<Deque<int[]>> waiting = new ArrayList<>(); // word and position
        for (int i = 0; i < 26; i++) waiting.add(new ArrayDeque<>());
        for (int w = 0; w < words.length; w++) waiting.get(words[w].charAt(0) - 'a').add(new int[]{w, 0});
        int done = 0;
        for (char c : s.toCharArray()) {
            Deque<int[]> bucket = waiting.get(c - 'a');
            for (int left = bucket.size(); left > 0; left--) {
                int[] e = bucket.poll();
                String word = words[e[0]];
                if (++e[1] == word.length()) done++;
                else waiting.get(word.charAt(e[1]) - 'a').add(e);
            }
        }
        return done;
    }
}
