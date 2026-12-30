package com.jk.explore.problems.leetcode.p0925.v1;

import java.util.ArrayList;
import java.util.List;

public class LongPressedName {

    public boolean isLongPressedName(String name, String typed) {
        List<int[]> a = groups(name), b = groups(typed);
        if (a.size() != b.size()) return false;
        for (int i = 0; i < a.size(); i++)
            if (a.get(i)[0] != b.get(i)[0] || a.get(i)[1] > b.get(i)[1]) return false;
        return true;
    }

    private List<int[]> groups(String s) {
        List<int[]> out = new ArrayList<>(); // character, length
        for (char c : s.toCharArray()) {
            if (out.isEmpty() || out.getLast()[0] != c) out.add(new int[]{c, 0});
            out.getLast()[1]++;
        }
        return out;
    }
}
