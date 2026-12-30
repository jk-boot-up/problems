package com.jk.explore.problems.leetcode.p0792.v2;

import java.util.ArrayList;
import java.util.List;

public class MatchingSubsequences {

    public int numMatchingSubseq(String s, String[] words) {
        List<List<Integer>> places = new ArrayList<>();
        for (int i = 0; i < 26; i++) places.add(new ArrayList<>());
        for (int i = 0; i < s.length(); i++) places.get(s.charAt(i) - 'a').add(i);
        int done = 0;
        for (String word : words) {
            int last = -1;
            for (int k = 0; k < word.length() && last < s.length(); k++) {
                List<Integer> list = places.get(word.charAt(k) - 'a');
                int lo = 0, hi = list.size();
                while (lo < hi) {
                    int mid = (lo + hi) >>> 1;
                    if (list.get(mid) > last) hi = mid;
                    else lo = mid + 1;
                }
                last = lo == list.size() ? s.length() : list.get(lo);
            }
            if (last < s.length()) done++;
        }
        return done;
    }
}
