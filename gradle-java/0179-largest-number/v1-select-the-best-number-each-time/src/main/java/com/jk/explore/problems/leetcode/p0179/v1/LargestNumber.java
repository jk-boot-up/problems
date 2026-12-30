package com.jk.explore.problems.leetcode.p0179.v1;

import java.util.ArrayList;
import java.util.List;

public class LargestNumber {

    public String largestNumber(int[] nums) {
        List<String> rest = new ArrayList<>();
        for (int x : nums) rest.add(String.valueOf(x));
        StringBuilder out = new StringBuilder();
        while (!rest.isEmpty()) {
            String best = rest.getFirst();
            for (String s : rest) if ((s + best).compareTo(best + s) > 0) best = s;
            rest.remove(best);
            out.append(best);
        }
        return out.charAt(0) == '0' ? "0" : out.toString();
    }
}
