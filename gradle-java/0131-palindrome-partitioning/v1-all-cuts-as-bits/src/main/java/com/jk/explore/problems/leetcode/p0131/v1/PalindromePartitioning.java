package com.jk.explore.problems.leetcode.p0131.v1;

import java.util.ArrayList;
import java.util.List;

public class PalindromePartitioning {

    public List<List<String>> partition(String s) {
        int gaps = s.length() - 1;
        List<List<String>> out = new ArrayList<>();
        for (int cuts = (1 << gaps) - 1; cuts >= 0; cuts--) {
            List<String> parts = new ArrayList<>();
            int start = 0;
            for (int i = 0; i <= gaps; i++) {
                if (i < gaps && (cuts >> (gaps - 1 - i) & 1) == 0) continue;
                parts.add(s.substring(start, i + 1));
                start = i + 1;
            }
            if (parts.stream().allMatch(p -> new StringBuilder(p).reverse().toString().equals(p))) out.add(parts);
        }
        return out;
    }
}
