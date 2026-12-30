package com.jk.explore.problems.leetcode.p0392.v3;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class IsSubsequence {

    public boolean isSubsequence(String s, String t) {
        List<List<Integer>> positions = new ArrayList<>();
        for (int c = 0; c < 26; c++) positions.add(new ArrayList<>());
        for (int j = 0; j < t.length(); j++) positions.get(t.charAt(j) - 'a').add(j);
        int next = 0;
        for (char c : s.toCharArray()) {
            List<Integer> places = positions.get(c - 'a');
            int k = Collections.binarySearch(places, next);
            if (k < 0) k = -k - 1;
            if (k == places.size()) return false;
            next = places.get(k) + 1;
        }
        return true;
    }
}
