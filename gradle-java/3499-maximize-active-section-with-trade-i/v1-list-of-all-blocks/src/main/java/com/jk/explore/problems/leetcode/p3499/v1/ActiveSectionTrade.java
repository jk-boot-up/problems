package com.jk.explore.problems.leetcode.p3499.v1;

import java.util.ArrayList;
import java.util.List;

public class ActiveSectionTrade {

    public int maxActiveSectionsAfterTrade(String s) {
        List<Integer> gaps = new ArrayList<>();
        int zeros = 0, gain = 0;
        for (String part : s.split("1")) {
            if (part.isEmpty()) continue;
            gaps.add(part.length());
            zeros += part.length();
        }
        for (int i = 1; i < gaps.size(); i++) gain = Math.max(gain, gaps.get(i - 1) + gaps.get(i));
        return s.length() - zeros + gain;
    }
}
