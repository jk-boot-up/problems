package com.jk.explore.problems.leetcode.p0089.v1;

import java.util.ArrayList;
import java.util.List;

public class GrayCode {

    public List<Integer> grayCode(int n) {
        List<Integer> codes = new ArrayList<>(List.of(0));
        for (int bit = 1; bit < 1 << n; bit <<= 1)
            for (int i = codes.size() - 1; i >= 0; i--) codes.add(codes.get(i) | bit);
        return codes;
    }
}
