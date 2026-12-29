package com.jk.explore.problems.leetcode.p1415.v2;

import java.util.*;

public class HappyString {

    public String getHappyString(int n, int k) {
        int block = 1 << n - 1;
        k--;
        if (k >= 3 * block) return "";
        char last = (char) ('a' + k / block);
        StringBuilder out = new StringBuilder().append(last);
        while (out.length() < n) {
            k %= block;
            block /= 2;
            char smaller = last == 'a' ? 'b' : 'a', larger = last == 'c' ? 'b' : 'c';
            last = k < block ? smaller : larger;
            out.append(last);
        }
        return out.toString();
    }
}
