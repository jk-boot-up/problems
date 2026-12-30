package com.jk.explore.problems.leetcode.p0989.v2;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class AddToArrayForm {

    public List<Integer> addToArrayForm(int[] num, int k) {
        List<Integer> out = new ArrayList<>();
        for (int i = num.length - 1; i >= 0 || k > 0; i--) {
            if (i >= 0) k += num[i];
            out.add(k % 10);
            k /= 10;
        }
        Collections.reverse(out);
        return out;
    }
}
