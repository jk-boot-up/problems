package com.jk.explore.problems.leetcode.p0784.v2;

import java.util.ArrayList;
import java.util.List;

public class LetterCasePermutation {

    public List<String> letterCasePermutation(String s) {
        List<String> out = new ArrayList<>();
        build(s.toCharArray(), 0, out);
        return out;
    }

    private void build(char[] a, int i, List<String> out) {
        if (i == a.length) {
            out.add(new String(a));
            return;
        }
        build(a, i + 1, out);
        if (!Character.isLetter(a[i])) return;
        a[i] ^= 32;
        build(a, i + 1, out);
        a[i] ^= 32;
    }
}
