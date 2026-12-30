package com.jk.explore.problems.leetcode.p0093.v1;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class RestoreIPAddresses {

    public List<String> restoreIpAddresses(String s) {
        List<String> out = new ArrayList<>();
        int n = s.length();
        for (int a = 1; a <= 3; a++) {
            for (int b = a + 1; b <= a + 3; b++) {
                for (int c = b + 1; c <= b + 3 && c < n; c++) {
                    String[] parts = {s.substring(0, a), s.substring(a, b), s.substring(b, c), s.substring(c)};
                    if (Arrays.stream(parts).allMatch(this::valid)) out.add(String.join(".", parts));
                }
            }
        }
        return out;
    }

    private boolean valid(String part) {
        if (part.length() > 3 || part.length() > 1 && part.charAt(0) == '0') return false;
        return Integer.parseInt(part) <= 255;
    }
}
