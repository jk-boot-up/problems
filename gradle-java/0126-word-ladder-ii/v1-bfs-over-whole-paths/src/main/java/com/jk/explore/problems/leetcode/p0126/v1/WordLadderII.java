package com.jk.explore.problems.leetcode.p0126.v1;

import java.util.ArrayList;
import java.util.List;

public class WordLadderII {

    public List<List<String>> findLadders(String beginWord, String endWord, List<String> wordList) {
        List<String> unused = new ArrayList<>(wordList);
        unused.remove(beginWord);
        List<List<String>> level = List.of(List.of(beginWord)), ladders = new ArrayList<>();
        while (!level.isEmpty() && ladders.isEmpty()) {
            List<List<String>> next = new ArrayList<>();
            MyHashSet<String> used = new MyHashSet<>();
            for (List<String> path : level) {
                for (String w : unused) {
                    if (!oneApart(path.getLast(), w)) continue;
                    List<String> longer = new ArrayList<>(path);
                    longer.add(w);
                    used.add(w);
                    next.add(longer);
                    if (w.equals(endWord)) ladders.add(longer);
                }
            }
            unused.removeIf(used::contains);
            level = next;
        }
        return ladders;
    }

    private boolean oneApart(String a, String b) {
        int diff = 0;
        for (int i = 0; i < a.length(); i++) if (a.charAt(i) != b.charAt(i)) diff++;
        return diff == 1;
    }
}
