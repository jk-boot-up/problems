package com.jk.explore.problems.leetcode.p0761.v2;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class SpecialBinaryString {

    public String makeLargestSpecial(String s) {
        List<String> blocks = new ArrayList<>();
        for (int i = 0, start = 0, open = 0; i < s.length(); i++) {
            open += s.charAt(i) == '1' ? 1 : -1;
            if (open == 0) {
                blocks.add("1" + makeLargestSpecial(s.substring(start + 1, i)) + "0");
                start = i + 1;
            }
        }
        blocks.sort(Comparator.reverseOrder());
        return String.join("", blocks);
    }
}
